import http.server
import socketserver
import json
import os
import sys
import shutil
import time
from pathlib import Path

PORT = 8765
BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "assets" / "audio" / "qaida"

def map_time_after_cuts(t, merged_cuts):
    offset = 0
    for cs, ce in merged_cuts:
        cd = ce - cs
        if t >= ce:
            offset += cd
        elif t > cs:
            return cs - offset
    return t - offset

class QaidaHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def end_headers(self):
        # Prevent aggressive browser caching of audio and json APIs
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_GET(self):
        path = self.path.split("?")[0] # strip query params
        if path == "/" or path == "/index.html":
            self.path = "/qaida_editor.html"
            return super().do_GET()
        
        elif path.startswith("/api/lessons"):
            # List available lessons
            lessons = []
            for f in sorted(AUDIO_DIR.glob("lesson_*.json")):
                num_str = f.stem.replace("lesson_", "")
                if num_str.isdigit():
                    num = int(num_str)
                    mp3_path = AUDIO_DIR / f"lesson_{num:02d}.mp3"
                    lessons.append({
                        "number": num,
                        "title": f"Lesson {num}",
                        "has_audio": mp3_path.exists(),
                        "json_path": str(f.relative_to(BASE_DIR))
                    })
            self.send_json(lessons)
            return

        elif path.startswith("/api/lesson/"):
            # Return specific lesson JSON
            parts = path.split("/")
            if len(parts) >= 4 and parts[3].isdigit():
                num = int(parts[3])
                json_path = AUDIO_DIR / f"lesson_{num:02d}.json"
                if json_path.exists():
                    with open(json_path, "r", encoding="utf-8") as f:
                        data = json.load(f)
                    self.send_json(data)
                    return
                else:
                    self.send_error(404, "Lesson JSON not found")
                    return

        elif path.startswith("/audio/"):
            # Serve audio file from assets/audio/qaida
            filename = path.replace("/audio/", "")
            file_path = AUDIO_DIR / filename
            if file_path.exists():
                self.send_response(200)
                self.send_header("Content-Type", "audio/mpeg")
                self.send_header("Content-Length", str(file_path.stat().st_size))
                self.send_header("Accept-Ranges", "bytes")
                self.end_headers()
                with open(file_path, "rb") as f:
                    shutil.copyfileobj(f, self.wfile)
                return
            else:
                self.send_error(404, "Audio file not found")
                return

        return super().do_GET()

    def do_POST(self):
        path = self.path.split("?")[0]
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        if path == "/api/audio/cut":
            # Cut an audio segment from MP3 and shift all subsequent box timings
            try:
                from pydub import AudioSegment
                
                req = json.loads(post_data.decode("utf-8"))
                lesson_num = req["lesson"]
                cut_start = int(req["cut_start_ms"])
                cut_end = int(req["cut_end_ms"])
                
                if cut_end <= cut_start:
                    self.send_json({"status": "error", "message": "cut_end_ms must be greater than cut_start_ms"})
                    return
                
                cut_duration = cut_end - cut_start
                mp3_path = AUDIO_DIR / f"lesson_{lesson_num:02d}.mp3"
                json_path = AUDIO_DIR / f"lesson_{lesson_num:02d}.json"
                
                # Backup folder
                backup_dir = AUDIO_DIR / "backup_cuts"
                backup_dir.mkdir(exist_ok=True)
                shutil.copy2(mp3_path, backup_dir / f"lesson_{lesson_num:02d}_before_cut_{cut_start}_{cut_end}.mp3")
                shutil.copy2(json_path, backup_dir / f"lesson_{lesson_num:02d}_before_cut_{cut_start}_{cut_end}.json")
                
                # 1. Edit MP3 using pydub with exact length (fade_out + fade_in, zero length loss, zero pops)
                audio = AudioSegment.from_file(mp3_path)
                part1 = audio[:cut_start].fade_out(5)
                part2 = audio[cut_end:].fade_in(5)
                new_audio = part1 + part2
                new_audio.export(mp3_path, format="mp3", bitrate="192k")
                
                # 2. Update JSON timings
                with open(json_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                
                for b in data.get("grid_boxes", []):
                    s = b["single_tap_start_ms"]
                    e = b["single_tap_end_ms"]
                    
                    if s >= cut_end:
                        b["single_tap_start_ms"] -= cut_duration
                        b["single_tap_end_ms"] -= cut_duration
                    elif e > cut_start and s < cut_start:
                        b["single_tap_end_ms"] -= cut_duration
                    elif s >= cut_start and e <= cut_end:
                        b["single_tap_start_ms"] = cut_start
                        b["single_tap_end_ms"] = cut_start
                    
                    for k in ["direct_only_start_ms", "direct_only_end_ms", "tahaajji_sequence_end_ms"]:
                        if k in b:
                            val = b[k]
                            if val >= cut_end:
                                b[k] = val - cut_duration
                            elif val > cut_start:
                                b[k] = cut_start
                
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                
                self.send_json({
                    "status": "ok",
                    "lesson": lesson_num,
                    "cut_start_ms": cut_start,
                    "cut_end_ms": cut_end,
                    "cut_duration_ms": cut_duration,
                    "message": f"Successfully cut {cut_duration}ms ({cut_start}ms to {cut_end}ms) and shifted all timings!"
                })
            except Exception as e:
                self.send_json({"status": "error", "message": str(e)})

        elif path.startswith("/api/lesson/") and path.endswith("/save"):
            parts = path.split("/")
            num = int(parts[3])
            json_path = AUDIO_DIR / f"lesson_{num:02d}.json"
            mp3_path = AUDIO_DIR / f"lesson_{num:02d}.mp3"
            
            try:
                raw_payload = json.loads(post_data.decode("utf-8"))
                
                # Check if payload contains virtual cuts
                if isinstance(raw_payload, dict) and "lesson_data" in raw_payload:
                    data = raw_payload["lesson_data"]
                    cuts = raw_payload.get("cuts", [])
                else:
                    data = raw_payload
                    cuts = []

                applied_cuts_count = 0
                total_cut_duration = 0

                # If there are cuts to apply to MP3 and JSON
                if cuts and mp3_path.exists():
                    from pydub import AudioSegment
                    
                    # 1. Clean & merge cuts
                    valid_cuts = []
                    for c in cuts:
                        s = int(c.get("start_ms", c.get("startMs", 0)))
                        e = int(c.get("end_ms", c.get("endMs", 0)))
                        if e > s:
                            valid_cuts.append([s, e])
                    
                    valid_cuts.sort(key=lambda x: x[0])
                    merged_cuts = []
                    for s, e in valid_cuts:
                        if not merged_cuts:
                            merged_cuts.append([s, e])
                        else:
                            last_s, last_e = merged_cuts[-1]
                            if s <= last_e:
                                merged_cuts[-1][1] = max(last_e, e)
                            else:
                                merged_cuts.append([s, e])

                    if merged_cuts:
                        applied_cuts_count = len(merged_cuts)
                        total_cut_duration = sum(e - s for s, e in merged_cuts)
                        
                        # Backup before cuts
                        backup_dir = AUDIO_DIR / "backup_cuts"
                        backup_dir.mkdir(exist_ok=True)
                        ts = int(time.time())
                        shutil.copy2(mp3_path, backup_dir / f"lesson_{num:02d}_before_save_{ts}.mp3")
                        shutil.copy2(json_path, backup_dir / f"lesson_{num:02d}_before_save_{ts}.json")
                        
                        # 2. Slice audio pieces
                        audio = AudioSegment.from_file(mp3_path)
                        pieces = []
                        prev_end = 0
                        for s, e in merged_cuts:
                            if s > prev_end:
                                pieces.append(audio[prev_end:s])
                            prev_end = e
                        if prev_end < len(audio):
                            pieces.append(audio[prev_end:])
                        
                        if pieces:
                            # Exact millisecond concatenation: fade_out(5) + fade_in(5) prevents clicks without losing length
                            new_audio = pieces[0].fade_out(5)
                            for p in pieces[1:]:
                                new_audio = new_audio + p.fade_in(5).fade_out(5)
                        else:
                            new_audio = audio
                            
                        new_audio.export(mp3_path, format="mp3", bitrate="192k")
                        
                        # 3. Shift timings in data using exact mapping
                        for b in data.get("grid_boxes", []):
                            for k in ["single_tap_start_ms", "single_tap_end_ms", "direct_only_start_ms", "direct_only_end_ms", "tahaajji_sequence_end_ms"]:
                                if k in b and b[k] is not None:
                                    b[k] = map_time_after_cuts(b[k], merged_cuts)

                # Save updated JSON
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                
                msg = f"Lesson {num} saved successfully!"
                if applied_cuts_count > 0:
                    msg += f" ({applied_cuts_count} cuts applied, {total_cut_duration}ms removed from MP3)"
                
                self.send_json({
                    "status": "ok", 
                    "message": msg,
                    "cuts_applied": applied_cuts_count,
                    "total_cut_ms": total_cut_duration
                })
            except Exception as e:
                self.send_json({"status": "error", "message": str(e)})
        
        elif path.startswith("/api/box/update"):
            # Update a single box's timing
            try:
                update = json.loads(post_data.decode("utf-8"))
                lesson_num = update["lesson"]
                box_num = update["box"]
                new_start = update.get("start_ms")
                new_end = update.get("end_ms")
                
                json_path = AUDIO_DIR / f"lesson_{lesson_num:02d}.json"
                with open(json_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                
                for box in data["grid_boxes"]:
                    if box["grid_box_number"] == box_num:
                        if new_start is not None:
                            box["single_tap_start_ms"] = new_start
                        if new_end is not None:
                            box["single_tap_end_ms"] = new_end
                        break
                
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                
                self.send_json({"status": "ok", "box": box_num, "start": new_start, "end": new_end})
            except Exception as e:
                self.send_json({"status": "error", "message": str(e)})
        
        else:
            self.send_error(404)

    def send_json(self, data):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), QaidaHandler) as httpd:
        print(f"Qaida Server running at http://localhost:{PORT}")
        httpd.serve_forever()
