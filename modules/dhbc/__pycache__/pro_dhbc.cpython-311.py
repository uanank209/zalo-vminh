# Source Generated with Decompyle++
# File: pro_dhbc.cpython-311.pyc (Python 3.11)

from datetime import datetime
import json
import os
import random
from threading import Thread
import time
import requests
from zlapi.models import *
from core.bot_sys import is_admin, read_settings, write_settings
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

def create_gradient_colors(num_colors):
    return range(num_colors)()


def interpolate_colors(colors, text_length, change_every):
    gradient = []
    num_segments = len(colors) - 1
    steps_per_segment = text_length // change_every + 1
# WARNING: Decompyle incomplete


def get_user_name_by_id(bot, author_id):
    user_info = bot.fetchUserInfo(author_id).changed_profiles[author_id]
    if not user_info.zaloName:
        return user_info.displayName
# WARNING: Decompyle incomplete


def create_menu_image(command_names, bot, author_id):
    pass
# WARNING: Decompyle incomplete

timeLimit = 300
game_sessions = { }
attendance_file = 'modules/dhbc/attendance.json'

def read_json(file):
    pass
# WARNING: Decompyle incomplete


def write_json(file, data):
    pass
# WARNING: Decompyle incomplete


def save_score(user_id, score):
    leaderboard = read_json('modules/dhbc/scoreboard.json')
    leaderboard[user_id] = leaderboard.get(user_id, 0) + score
    write_json('modules/dhbc/scoreboard.json', leaderboard)


def handle_attendance(user_id, client, thread_id, thread_type):
    today = datetime.today().strftime('%Y-%m-%d')
    attendance_data = read_json(attendance_file)
    if str(user_id) in attendance_data and attendance_data[str(user_id)] == today:
        client.sendMessage(Message(text = '⚠️ Bạn đã điểm danh hôm nay rồi. Bạn chỉ có thể điểm danh một lần trong ngày.'), thread_id = thread_id, thread_type = thread_type)
        return None
    attendance_data[str(user_id)] = None
    write_json(attendance_file, attendance_data)
    save_score(user_id, 100)
    client.sendMessage(Message(text = '🎉 Chúc mừng bạn đã điểm danh thành công và nhận 100 điểm!'), thread_id = thread_id, thread_type = thread_type)


def get_current_top_and_score(user_id):
    pass
# WARNING: Decompyle incomplete


def get_image_dimensions(url, headers):
    response = requests.get(url, headers = headers)
    response.raise_for_status()
    image = Image.open(BytesIO(response.content))
    image.verify()
    return image.size
# WARNING: Decompyle incomplete

asked_questions = set()

def send_next_question(thread_id, thread_type, client):
    pass
# WARNING: Decompyle incomplete


def get_user_name_by_id(bot, author_id):
    user_info = bot.fetchUserInfo(author_id).changed_profiles[author_id]
    if not user_info.zaloName:
        return user_info.displayName
# WARNING: Decompyle incomplete


def handle_answer(message, thread_id, thread_type, user_id, client, is_correct, is_quitting = (False,)):
    (position, user_score) = get_current_top_and_score(user_id)
    user = get_user_name_by_id(client, user_id)
    if isinstance(message, dict) and 'tukhoa' in message:
        correct_answer = message['tukhoa']
    elif thread_id in game_sessions:
        session = game_sessions[thread_id]
        for msg_id, data in session.items():
            correct_answer = data['tukhoa']
    correct_answer = None
    if is_quitting:
        save_score(user_id, -5)
        response_message = f'''❌ {user} đã đầu hàng!\n{user} bị trừ [20] điểm khi đầu hàng\nTổng điểm: {user_score - 20}\nTop: {position} trong bảng xếp hạng.\nBạn sẽ bị trừ 5 điểm khi không trả lời.'''
    elif is_correct:
        save_score(user_id, 10)
        response_message = f'''🎉 Chúc mừng {user} đã trả lời đúng!\n{user} được cộng [10] điểm khi trả lời đúng\nTổng điểm: {user_score + 10}\nTop: {position} trong bảng xếp hạng.'''
    else:
        save_score(user_id, -5)
        response_message = f'''❌ Rất tiếc {user} đã trả lời sai.\n{user} bị trừ [5] điểm khi trả lời sai\nTổng điểm: {user_score - 5}\nTop: {position} trong bảng xếp hạng.'''
    leaderboard_message = get_leaderboard(client)
    response_message += f'''\n=============================\n{leaderboard_message}'''
    mention = Mention(uid = user_id, length = len(user), offset = response_message.index(user))
    client.send(Message(text = response_message, mention = mention), thread_id = thread_id, thread_type = thread_type)
    if not is_correct or is_quitting:
        if thread_id in game_sessions:
            del game_sessions[thread_id]
        send_next_question(thread_id, thread_type, client)
        return None
    return None
    return None
# WARNING: Decompyle incomplete


def handle_quit_command(message, thread_id, thread_type, user_id, client):
    if thread_id in game_sessions:
        session = game_sessions[thread_id]
        for msg_id, data in session.items():
            handle_answer(message, thread_id, thread_type, user_id, client, is_correct = False, is_quitting = True)
            del game_sessions[thread_id][msg_id]
            return None
            client.sendMessage(Message(text = '⚠️ Bạn chưa tham gia câu hỏi nào để đầu hàng.'), thread_id = thread_id, thread_type = thread_type)
            return None


def get_leaderboard(client):
    leaderboard = read_json('modules/dhbc/scoreboard.json')
    sorted_leaderboard = sorted(leaderboard.items(), key = (lambda x: x[1]), reverse = True)
    leaderboard_message = '🎉 Bảng xếp hạng 🎯:\n'
# WARNING: Decompyle incomplete


def send_answer_for_admin(thread_id, thread_type, client):
    if not thread_id not in game_sessions or game_sessions[thread_id]:
        client.sendMessage(Message(text = '⚠️ Không có câu hỏi nào đang chờ giải đáp.'), thread_id = thread_id, thread_type = thread_type)
        return None
    session = None[thread_id]
# WARNING: Decompyle incomplete

duck_base_image_path = 'modules/dhbc/assets/duck.png'
waiting_image_path = 'modules/dhbc/assets/waiting.png'
duck_race_gif_path = 'modules/dhbc/assets/duck_race.gif'
num_ducks = 10
ducks = range(num_ducks)()

def create_duck_image(duck_number, output_path):
    base_image = Image.open(duck_base_image_path)
    draw = ImageDraw.Draw(base_image)
    font = ImageFont.truetype('arial unicode ms.otf', 50)
    text_position = (base_image.width // 2 - 20, base_image.height // 2 - 20)
    draw.text(text_position, duck_number, fill = 'red', font = font)
    base_image.save(output_path)
    return None
# WARNING: Decompyle incomplete


def start_duck_race(thread_id, thread_type, client, player_choice):
    if player_choice not in ducks:
        client.sendMessage(Message(text = '❌ Vịt bạn chọn không hợp lệ! Vui lòng chọn lại số vịt.'), thread_id = thread_id, thread_type = thread_type)
        return None
    None.sendMessage(Message(text = '🦆 Cuộc đua vịt sắp bắt đầu! Vui lòng chờ...'), thread_id = thread_id, thread_type = thread_type)
    client.sendLocalImage(waiting_image_path, thread_id = thread_id, thread_type = thread_type)
    time.sleep(5)
# WARNING: Decompyle incomplete


def handle_bc_on(bot, thread_id):
    settings = read_settings(bot.uid)
    if 'bc' not in settings:
        settings['bc'] = { }
    settings['bc'][thread_id] = True
    write_settings(bot.uid, settings)
    return f'''🚦Lệnh {bot.prefix}bc đã được Bật 🚀 trong nhóm này ✅'''


def handle_bc_off(bot, thread_id):
    settings = read_settings(bot.uid)
    if 'bc' in settings and thread_id in settings['bc']:
        settings['bc'][thread_id] = False
        write_settings(bot.uid, settings)
        return f'''🚦Lệnh {bot.prefix}bc đã Tắt ⭕️ trong nhóm này ✅'''


def handle_dhbc_command(client, message_object, author_id, thread_id, thread_type, message):
    settings = read_settings(client.uid)
    user_message = message.replace(f'''{client.prefix}bc ''', '').strip().lower()
    if user_message == 'on':
        if not is_admin(client, author_id):
            response = '❌Bạn không phải admin bot!'
        else:
            response = handle_bc_on(client, thread_id)
        client.replyMessage(Message(text = response), thread_id = thread_id, thread_type = thread_type, replyMsg = message_object)
        return None
    if None == 'off':
        if not is_admin(client, author_id):
            response = '❌Bạn không phải admin bot!'
        else:
            response = handle_bc_off(client, thread_id)
        client.replyMessage(Message(text = response), thread_id = thread_id, thread_type = thread_type, replyMsg = message_object)
        return None
    if not None.get('bc', { }).get(thread_id, False):
        return None
    content = None.strip().split()
    commands = 'bc'
    if len(content) < 2:
        msg = {
            '📝 Bắt đầu trò chơi': f'''({client.prefix}{commands} batdau)''',
            '🎁 Nhận quà hàng ngày': f'''({client.prefix}{commands} daily)''',
            '🏆 Xem bảng xếp hạng': f'''({client.prefix}{commands} bxh)''',
            '🦆 Đua vịt': f'''({client.prefix}{commands} duavit [số vịt])''',
            '✋ Đầu hàng': f'''({client.prefix}{commands} dauhang)''',
            '💬 Đầu hàng': f'''({client.prefix}{commands} dapans)''' }
        (temp_image_path, menu_message) = create_menu_image(msg, client, author_id)
        client.sendLocalImage(temp_image_path, thread_id = thread_id, thread_type = thread_type, message = Message(text = menu_message, mention = Mention(author_id, length = len(f'''{get_user_name_by_id(client, author_id)}'''), offset = 0)), height = 500, width = 1280)
        os.remove(temp_image_path)
        return None
    if None(content) >= 2:
        command = content[1].lower()
    if content[1] == 'daily':
        handle_attendance(author_id, client, thread_id, thread_type)
        return None
    if None[1] == 'batdau':
        save_score(author_id, -5)
        send_next_question(thread_id, thread_type, client)
        return None
    if None[1] == 'bxh':
        leaderboard_message = get_leaderboard()
        client.sendMessage(Message(text = leaderboard_message), thread_id = thread_id, thread_type = thread_type)
        return None
    if None[1] == 'duavit':
        if len(content) < 3:
            client.sendMessage(Message(text = '❌ Vui lòng chọn số vịt bằng cách nhập: [-bc duavit [số vịt]]'), thread_id = thread_id, thread_type = thread_type)
            return None
        duck_number = None[2]
        if duck_number.isdigit() and int(duck_number) < 1 or int(duck_number) > 100:
            client.sendMessage(Message(text = '❌ Số vịt không hợp lệ! Vui lòng chọn một số từ 1 đến 100.'), thread_id = thread_id, thread_type = thread_type)
            return None
        player_choice = f'''{duck_number}'''
        start_duck_race(thread_id, thread_type, client, player_choice)
        return None
    if None[1] == 'dapans':
        send_answer_for_admin(thread_id, thread_type, client)
        if not is_admin(client, author_id):
            msg = '• Không đủ đẳng cấp để sử dụng!!\n'
            styles = MultiMsgStyle([
                MessageStyle(offset = 0, length = 2, style = 'color', color = '#f38ba8', auto_format = False),
                MessageStyle(offset = 2, length = len(msg) - 2, style = 'color', color = '#cdd6f4', auto_format = False),
                MessageStyle(offset = 0, length = len(msg), style = 'font', size = '13', auto_format = False)])
            client.replyMessage(Message(text = msg, style = styles), message_object, thread_id, thread_type)
            return None
        return None
    if None[1] == 'dauhang':
        handle_quit_command(message, thread_id, thread_type, author_id, client)
        return None
# WARNING: Decompyle incomplete

