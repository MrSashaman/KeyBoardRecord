import keyboard
import json
import os

keys_pressed = []

json_file_path = "key_log.json"

def on_key_press(event):
    keys_pressed.append({
        'name': event.name,
        'time': event.time,
        'event_type': event.event_type
    })
    save_to_json(keys_pressed, json_file_path)
    print(f"Нажата клавиша: {event.name}")

def save_to_json(data, file_path):
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

if os.path.exists(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        keys_pressed = json.load(f)

keyboard.on_press(on_key_press)

keyboard.wait('')

save_to_json(keys_pressed, json_file_path)

