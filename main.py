import asyncio
import random
import time
import traceback
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from telegram.error import RetryAfter, Forbidden

BOT_TOKENS = [
    "9233403827:AAFRkj8vi2LoSsjDi97S2LmOD7mS685y3bw",
    "9279366934:AAFRSjewjs-rNomczJPxEoF1-7nqvvZrvs4",
    "TOKEN3",
    
] 
LOOP_DELAY = 0.01 
OWNER_ID = 6699215837 
MENU_PHOTO_PATH = "menu.jpg" 
sudo_users = set()

running_loops = {}
prefixes = {}
stats = {"total_changes": 0}
last_change_time = 0 

# ====== TEMPLATES ======
NCENG_TEMPLATES = ["🌀 {target} SON OF BITCH 🌀","🌀 {target} ASS HOLE 🌀","🌀 {target} PIGGY 🌀","🌀 {target} FUCK YOU 🌀","🌀 {target}SUCK MY COCK 🌀","🌀 {target} MOTHER FUCKER 🌀","🌀 {target} SLAVE 🌀","🌀 {target} BLODDY WHORE 🌀","🌀 {target} SON OF HOE 🌀","🌀 {target} SISTER FUCKER 🌀","🌀 KARTIK BANGING {target} SISTER ON TIME 🌀",]
NCFOL_TEMPLATES = ["𝜗𝜚⋆₊🍁˚{target} 𝙏𝙀𝙍𝗜 𝙈𝘼 𝙆O 𝘾𝗛𝗢𝗗𝗞𝗘 𝗗𝗨𝗦𝗧𝗕𝗜𝗡 𝗠𝗘 𝗙𝗘𝗞𝗗𝗨𝗡𝗚𝗔 ","𝜗𝜚⋆₊🌱˚{target} 𝙏𝙀𝙍𝗜 𝙈𝘼 𝙆O 𝘾𝗛𝗢𝗗𝗞𝗘 𝗗𝗨𝗦𝗧𝗕𝗜𝗡 𝗠𝗘 𝗙𝗘𝗞𝗗𝗨𝗡𝗚𝗔 ","𝜗𝜚⋆₊🌿˚{target} 𝙏𝙀𝙍𝗜 𝙈𝘼 𝙆O 𝘾𝗛𝗢𝗗𝗞𝗘 𝗗𝗨𝗦𝗧𝗕𝗜𝗡 𝗠𝗘 𝗙𝗘𝗞𝗗𝗨𝗡𝗚𝗔 ","𝜗𝜚⋆₊🍃˚{target} 𝙏𝙀𝙍𝗜 𝙈𝘼 𝙆O 𝘾𝗛𝗢𝗗𝗞𝗘 𝗗𝗨𝗦𝗧𝗕𝗜𝗡 𝗠𝗘 𝗙𝗘𝗞𝗗𝗨𝗡𝗚𝗔 ","𝜗𝜚⋆₊☘️˚{target} 𝙏𝙀𝙍𝗜 𝙈𝘼 𝙆O 𝘾𝗛𝗢𝗗𝗞𝗘 𝗗𝗨𝗦𝗧𝗕𝗜𝗡 𝗠𝗘 𝗙𝗘𝗞𝗗𝗨𝗡𝗚𝗔 ","𝜗𝜚⋆₊🍀˚{target} 𝙏𝙀𝙍𝗜 𝙈𝘼 𝙆O 𝘾𝗛𝗢𝗗𝗞𝗘 𝗗𝗨𝗦𝗧𝗕𝗜𝗡 𝗠𝗘 𝗙𝗘𝗞𝗗𝗨𝗡𝗚𝗔 ","𝜗𝜚⋆₊🪴˚{target} 𝙏𝙀𝙍𝗜 𝙈𝘼 𝙆O 𝘾𝗛𝗢𝗗𝗞𝗘 𝗗𝗨𝗦𝗧𝗕𝗜𝗡 𝗠𝗘 𝗙𝗘𝗞𝗗𝗨𝗡𝗚𝗔 ",]
NCFOOD_TEMPLATES = [
    "{target} 🍕", "{target} 🍔", "{target} 🌭", "{target} 🍟", "{target} 🍗",
    "{target} 🍖", "{target} 🍿", "{target} 🧀", "{target} 🥪", "{target} 🌮",
    "{target} 🌯", "{target} 🥙", "{target} 🧆", "{target} 🥚", "{target} 🍳",
    "{target} 🥞", "{target} 🧇", "{target} 🥓", "{target} 🍣", "{target} 🍱",
    "{target} 🍜", "{target} 🍲", "{target} 🍛", "{target} 🍝", "{target} 🍰",
    "{target} 🧁", "{target} 🍦", "{target} 🍩", "{target} 🍪", "{target} 🍫",
    "{target} 🍬", "{target} 🍭", "{target} 🍎", "{target} 🍓", "{target} 🍉",
    "🍕 {target}", "🍔 {target}", "🍗 {target}", "🍣 {target}", "🍰 {target}",
    "🍜 {target} 😋", "🍔 {target} 🔥", "🍕 {target} ❤️", "🍦 {target} ✨"
]
NCANI_TEMPLATES = [
    "{target} 🐶", "{target} 🐱", "{target} 🐭", "{target} 🐹", "{target} 🐰",
    "{target} 🦊", "{target} 🐻", "{target} 🐼", "{target} 🐨", "{target} 🐯",
    "{target} 🦁", "{target} 🐮", "{target} 🐷", "{target} 🐸", "{target} 🐵",
    "{target} 🦄", "{target} 🐺", "{target} 🦅", "{target} 🐍", "{target} 🦋",
    "🐶 {target}", "🐱 {target}", "🦁 {target}", "🐼 {target}", "🦄 {target}"
]
NCGOTHIC_TEMPLATES = [
    "{target} 🖤", "{target} ⛓️", "{target} 🥀", "{target} 🦇",
    "{target} 💀", "{target} 🕷️", "{target} 🕯️", "{target} 🪦",
    "{target} 🌙", "{target} 🩸", "{target} ⚰️", "{target} 🦴",
    "{target} 🌑", "{target} 🖤", "{target} ⛓️", "{target} 🥀",
    "🖤 {target}", "⛓️ {target}", "💀 {target}", "🥀 {target}",
    "🌙 {target}", "🕯️ {target}", "⚰️ {target}", "🩸 {target}",
    "🖤 {target} 🖤", "⛓️ {target} ⛓️", "💀 {target} 💀", "🥀 {target} 🥀"
]
NCZODIAC_TEMPLATES = [
    "{target} ♈", "{target} ♉", "{target} ♊", "{target} ♋",
    "{target} ♌", "{target} ♍", "{target} ♎", "{target} ♏",
    "{target} ♐", "{target} ♑", "{target} ♒", "{target} ♓",
    "♈ {target}", "♉ {target}", "♊ {target}", "♋ {target}",
    "♌ {target}", "♍ {target}", "♎ {target}", "♏ {target}",
    "♐ {target}", "♑ {target}", "♒ {target}", "♓ {target}"
]
NCFLAG_TEMPLATES = [
    "{target} 🇮🇳", "{target} 🇺🇸", "{target} 🇬🇧", "{target} 🇨🇦", "{target} 🇦🇺",
    "{target} 🇦🇪", "{target} 🇸🇦", "{target} 🇶🇦", "{target} 🇰🇼", "{target} 🇧🇭",
    "{target} 🇯🇵", "{target} 🇰🇷", "{target} 🇨🇳", "{target} 🇭🇰", "{target} 🇸🇬",
    "{target} 🇹🇭", "{target} 🇲🇾", "{target} 🇮🇩", "{target} 🇵🇭", "{target} 🇻🇳",
    "{target} 🇹🇷", "{target} 🇷🇺", "{target} 🇺🇦", "{target} 🇩🇪", "{target} 🇫🇷",
    "{target} 🇮🇹", "{target} 🇪🇸", "{target} 🇵🇹", "{target} 🇳🇱", "{target} 🇨🇭",
    "{target} 🇧🇷", "{target} 🇲🇽", "{target} 🇦🇷", "{target} 🇨🇱", "{target} 🇨🇴",
    "{target} 🇿🇦", "{target} 🇪🇬", "{target} 🇳🇬", "{target} 🇰🇪", "{target} 🇲🇦",
    "{target} 🇵🇰", "{target} 🇧🇩", "{target} 🇱🇰", "{target} 🇳🇵", "{target} 🇦🇫",
    "{target} 🇮🇱", "{target} 🇮🇷", "{target} 🇮🇶", "{target} 🇬🇷", "{target} 🇵🇱",
    "{target} 🇸🇪", "{target} 🇳🇴", "{target} 🇫🇮", "{target} 🇩🇰", "{target} 🏴‍☠️"
]
MOON_TEMPLATES = ["🌑{target}🌑","🌒{target}🌒","🌓{target}🌓","🌔{target}🌔","🌕{target}🌕","🌖{target}🌖","🌗{target}🌗","🌘{target}🌘","🌙{target}🌙","🌛{target}🌛","🌜{target}🌜","🌝{target}🌝","🌚{target}🌚"]
NCUNI_TEMPLATES = [
    "🌀 {target}", "🌟 {target}", "🌌 {target}", "🌠 {target}", "🌙 {target}",
    "☀️ {target}", "🌍 {target}", "🌎 {target}", "🌏 {target}", "🪐 {target}",
    "🌕 {target}", "🌖 {target}", "🌗 {target}", "🌘 {target}", "🌑 {target}",
    "⭐ {target}", "✨ {target}", "💫 {target}", "☄️ {target}", "🌈 {target}",
    "👨‍🚀 {target}", "🛸 {target}", "🚀 {target}", "🛰️ {target}", "🔭 {target}",
    "🌌  {target}", "🌟  {target}", "🌀  {target}", "✨  {target}", "🌠  {target}"
]
NCFLWR_TEMPLATES = [
    "🌹 {target} 🌹",
    "🌸 {target} 🌸",
    "🌻 {target} 🌻",
    "🌷 {target} 🌷",
    "🌺 {target} 🌺",
    "🌼 {target} 🌼",
    "🌾 {target} 🌾",
    "🌿 {target} 🌿",
    "💐 {target} 💐",
    "🏵️ {target} 🏵️",
    "🌼⋆ {target} ⋆🌼",
    "🌸✨ {target} ✨🌸",
    "🌹🔥 {target} 🔥🌹",
    "💐👑 {target} 👑💐",
    "🌷💫 {target} 💫🌷"
]
NCSTATE_TEMPLATES = [
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 DELHI 🏙️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 UP 🕌",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 BIHAR 🌾",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 RAJASTHAN 👑",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 MAHARASHTRA 🌆",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 GUJARAT 🦁",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 PUNJAB 💪",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 HARYANA 🚜",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 MP 🏞️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 WB 🌉",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 KARNATAKA 💻",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 TN 🌊",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 KERALA 🌴",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 AP 🌶️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 TELANGANA 🏰",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 ORISSA ⛩️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 JHARKHAND 🌳",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 CHHATTISGARH 🍚",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 ASSAM 🍵",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 HP 🏔️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 UTTARAKHAND 🕉️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 GOA 🏖️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 TRIPURA 🥁",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 MANIPUR ⚽",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 MEGHALAYA ☁️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 NAGALAND 🎭",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 MIZORAM 🌲",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 ARUNACHAL 🏔️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 SIKKIM 🏔️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 J&K ❄️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 LADAKH 🏔️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 PONDICHERRY 🌊",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 CHANDIGARH 🏛️",
    "{target} - ᴛ𝐄ʀ𝐈 𝐌𝐚𝐚 𝘒𝘪 𝘾𝙪ᴅ𝐚𝐈 𝘐𝘯 ANDAMAN 🏝️"
]
NCEMO_PATTERNS = ["{e1} {target} xx{num}xx {e2}","{e1} {target} ~×{num}×~ {e2}","{e1} {target} ~¥{e3}{num}{e3}¥~ {e2}","{e1} {target} ~~{num}~~ {e2}","{e1} {target} ~×{e3}{num}{e3}×~ {e2}"]
NCEMOJI_LIST = ["🧠","🔥","💎","👑","⚡","💀","🌙","⭐","🦑","🍓","🌸","💥","🌀","🎯","🏆","🖤","💜","❤️","😭","😂","🤣","🔥"]

NCFANCY_TEMPLATES = [
    "{target} 𝑨𝒏𝒕𝒔 𝑰𝒏 𝒀𝒐𝒖𝒓 𝑨𝒔𝒔🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･🪼⋆｡𖦹°🫧⋆.ೃ࿔*:･⋆.˚🪼༘⋆",
    "{target} 𝑨𝒏𝒕𝒔 𝑰𝒏 𝒀𝒐𝒖𝒓 𝑨𝒔𝒔🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･🐬⋆｡𖦹°🫧⋆.ೃ࿔*:･",
    "{target} 𝑨𝒏𝒕𝒔 𝑰𝒏 𝒀𝒐𝒖𝒓 𝑨𝒔𝒔🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･🐳⋆｡𖦹°🫧⋆.ೃ࿔*:･",
    "{target} 𝑨𝒏𝒕𝒔 𝑰𝒏 𝒀𝒐𝒖𝒓 𝑨𝒔𝒔🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･🦀⋆｡𖦹°🫧⋆.ೃ࿔*:･",
    "{target} 𝑨𝒏𝒕𝒔 𝑰𝒏 𝒀𝒐𝒖𝒓 𝑨𝒔𝒔🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･🐊⋆｡𖦹°🫧⋆.ೃ࿔*:･",
    "{target} 𝑨𝒏𝒕𝒔 𝑰𝒏 𝒀𝒐𝒖𝒓 𝑨𝒔𝒔🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･🦭⋆｡𖦹°🫧⋆.ೃ࿔*:･",
    "{target} 𝑨𝒏𝒕𝒔 𝑰𝒏 𝒀𝒐𝒖𝒓 𝑨𝒔𝒔🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･🐙⋆｡𖦹°🫧⋆.ೃ࿔*:･",
]

TEMPLATES = {
    "nceng": NCENG_TEMPLATES, "ncfol": NCFOL_TEMPLATES, "ncfood": NCFOOD_TEMPLATES,
    "ncani": NCANI_TEMPLATES, "ncgothic": NCGOTHIC_TEMPLATES, "nczodiac": NCZODIAC_TEMPLATES,
    "ncflag": NCFLAG_TEMPLATES, "moon": MOON_TEMPLATES, "ncuni": NCUNI_TEMPLATES,
    "ncflwr": NCFLWR_TEMPLATES, "ncstate": NCSTATE_TEMPLATES, "ncfancy": NCFANCY_TEMPLATES
}

MESSAGES = {
    "nceng": {"desc": "ENGLISH", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncfol": {"desc": "FANCY", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncfood": {"desc": "FOOD", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncani": {"desc": "ANIMAL", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncgothic": {"desc": "GOTHIC", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "nczodiac": {"desc": "ZODIAC", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncflag": {"desc": "FLAG", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "moon": {"desc": "MOON", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncuni": {"desc": "UNIVERSE", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncflwr": {"desc": "FLOWER", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncstate": {"desc": "STATE", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncemo": {"desc": "EMOJI", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"},
    "ncfancy": {"desc": "FANCY EMOJI", "on": "🚀 **NC SYSTEM ENGAGED**", "off": "⚠️ **NC SYSTEM TERMINATED**"}
}

#  UTILITIES 
def get_prefix(chat_id): return prefixes.get(chat_id, "!")

def is_authorized(user_id, chat_id): 
    return user_id == OWNER_ID or user_id in sudo_users

def get_target(update, args):
    if update.message.reply_to_message: 
        return update.message.reply_to_message.from_user.first_name
    if args: 
        return args
    return update.effective_chat.title

async def flood_safe_set_title(bot, chat_id, title):
    global last_change_time
    now = time.time()
    if now - last_change_time < LOOP_DELAY:
        await asyncio.sleep(LOOP_DELAY - (now - last_change_time))
    try:
        await bot.set_chat_title(chat_id=chat_id, title=title[:255])
        stats["total_changes"] += 1
        last_change_time = time.time()
        return True
    except RetryAfter as e: await asyncio.sleep(e.retry_after + 1); return True
    except Forbidden: return False
    except Exception as e: print(f"[ERROR] {e}"); return False

# NC LOOP ENGINE 
async def run_loop(update, context, cmd_name, target):
    chat_id = update.effective_chat.id
    prefix = get_prefix(chat_id)
    if chat_id not in running_loops: running_loops[chat_id] = {}
    running_loops[chat_id][cmd_name] = True
    await update.message.reply_text(
        f"**⚡ SIREN MODULE ACTIVE ⚡**\n"
        f"**» Module:** `{MESSAGES[cmd_name]['desc']}`\n"
        f"**» Target:** `{target}`\n"
        f"**» Delay:** `{LOOP_DELAY}s`\n"
        f"**» Stop:** `{prefix}stop{cmd_name}`\n"
        f"`This will run until you stop it manually`",
        parse_mode="Markdown")
    bot_tasks = [run_single_bot(token, chat_id, cmd_name, target, i) for i, token in enumerate(BOT_TOKENS)]
    await asyncio.gather(*bot_tasks)

async def run_single_bot(token, chat_id, cmd_name, target, bot_index):
    try:
        app = Application.builder().token(token).build()
        bot = app.bot
        await app.initialize()
        while running_loops.get(chat_id, {}).get(cmd_name):
            await asyncio.sleep(bot_index * 0.2)
            if cmd_name == "ncemo":
                e1, e2 = random.sample(NCEMOJI_LIST, 2)
                num = random.randint(1, 9999)
                pattern = random.choice(NCEMO_PATTERNS)
                new_name = pattern.format(e1=e1, e2=e2, target=target, num=num)[:255]
            else:
                templates = TEMPLATES[cmd_name]
                new_name = random.choice(templates).format(target=target)[:255]
            await flood_safe_set_title(bot, chat_id, new_name)
    except Exception as e: print(f"[BOT {bot_index} ERROR] {e}")

# ====== MENU SIREN ======
async def send_menu(update, context, prefix):
    menu = f"""
**⚡ SIREN v3.8 ⚡**
`The Ghost in the Group`

**» Status:** `ONLINE`
**» Units Deployed:** `11/11`
**» Protocol:** `ULTRA SPEED`
**» Prefix:** `{prefix}`

━━━━━━━━━━
**💀 NC MODULES**
━━━━━━━━━━━━━━━━━━
`{prefix}nceng` » English Rage
`{prefix}ncfol` » Fancy Roast 
`{prefix}ncfood` » Food Spam
`{prefix}ncani` » Animal Spam
`{prefix}ncgothic` » Gothic Dark
`{prefix}nczodiac` » Zodiac Vibes
`{prefix}ncflag` » Country Flags
`{prefix}moon` » Moon Phases
`{prefix}ncuni` » Universe
`{prefix}ncflwr` » Flower Aesthetic
`{prefix}ncstate` » State Roast
`{prefix}ncemo` » Emoji Chaos
`{prefix}ncfancy` » Fancy Emoji

━━━━━━━━━━━━━━━━━━
**🛑 STOP MODULES**
━━━━━━━━━━━━━━━━━━
`{prefix}stopnceng` `{prefix}stopncfol`
`{prefix}stopncfood` `{prefix}stopncani`
`{prefix}stopncgothic` `{prefix}stopnczodiac`
`{prefix}stopncflag` `{prefix}stopmoon`
`{prefix}stopncuni` `{prefix}stopncflwr`
`{prefix}stopncstate` `{prefix}stopncemo`
`{prefix}stopncfancy`

━━━━━━━━━━
**⚙️ UTILITY**
━━━━━━━━━━━━━━━━━━
`{prefix}ping` » Check Speed
`{prefix}sudo` » Grant Access [Reply]
`{prefix}unsudo` » Revoke Access [Reply]
`{prefix}stopll` » Emergency Kill Switch
`{prefix}ncstats` » System Stats
`{prefix}ncmenu` » Show This Menu

**Note:** Reply to someone + `!nceng` for target name
"""
    try:
        with open(MENU_PHOTO_PATH, 'rb') as photo:
            await context.bot.send_photo(chat_id=update.effective_chat.id, photo=photo, caption=menu, parse_mode="Markdown")
    except Exception as e:
        print(f"[ERROR] Photo nahi mili: {e}")
        await update.message.reply_text(menu, parse_mode="Markdown")

# HANDLER 
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text: return
    text = update.message.text.strip()
    chat_id = update.effective_chat.id
    user_id = update.effective_user.id
    prefix = get_prefix(chat_id)

    if not text.startswith(prefix): return
    parts = text[len(prefix):].strip().split(maxsplit=1)
    cmd_text = parts[0]
    args = parts[1] if len(parts) > 1 else ""

    
    if cmd_text == "ping":
        start = time.time()
        msg = await update.message.reply_text("🏓 PING...")
        end = time.time()
        latency = round((end - start) * 1000)
        await msg.edit_text(f"🏓 PONG\nBot Latency: {latency}ms\nStatus: ONLINE")
        return

    if cmd_text == "sudo":
        if not is_authorized(user_id, chat_id):
            return await update.message.reply_text("❌ ACCESS DENIED\nReason: Owner privileges required")
        if not update.message.reply_to_message:
            return await update.message.reply_text(f"⚠️ INVALID USAGE\nUsage: Reply to a user and send {prefix}sudo")
        
        target_id = update.message.reply_to_message.from_user.id
        target_name = update.message.reply_to_message.from_user.first_name
        
        
        sudo_users.add(target_id)

        return await update.message.reply_text(
            f"✅ PERMISSION GRANTED (GLOBAL)\n"
            f"» User: {target_name}\n"
            f"» User ID: {target_id}\n"
            f"» Access Level: Global Sudo Operator\n"
            f"» Granted by: {update.effective_user.first_name}",
            parse_mode="Markdown"
        )

    if cmd_text == "unsudo":
        if not is_authorized(user_id, chat_id): 
            return await update.message.reply_text("❌ ACCESS DENIED\nReason: Owner privileges required")
        if not update.message.reply_to_message: 
            return await update.message.reply_text(f"⚠️ INVALID USAGE\nUsage: Reply to a user and send {prefix}unsudo")
    
        target_id = update.message.reply_to_message.from_user.id
        target_name = update.message.reply_to_message.from_user.first_name
    
        
        sudo_users.discard(target_id)
    
        return await update.message.reply_text(
            f"⛔ PERMISSION REVOKED\n"
            f"» User: {target_name}\n"
            f"» User ID: {target_id}\n"
            f"» Access Level: Revoked\n"
            f"» Revoked by: {update.effective_user.first_name}",
            parse_mode="Markdown"
       )

    if cmd_text == "setprefix":
        if not is_authorized(user_id, chat_id): return await update.message.reply_text("❌ **ACCESS DENIED**")
        if not args: return await update.message.reply_text(f"**USAGE:** `{prefix}setprefix <new_prefix>`\n**Example:** `{prefix}setprefix #`", parse_mode="Markdown")
        prefixes[chat_id] = args
        return await update.message.reply_text(f"✅ **PREFIX UPDATED**\n`New Prefix:` `{args}`")

    if cmd_text == "ncmenu": return await send_menu(update, context, prefix)
    if cmd_text == "ncstats": return await update.message.reply_text(f"📊 **SIREN STATS**\n`Total Name Changes:` `{stats['total_changes']}`\n`Active Units:` `{len(BOT_TOKENS)}`")
    if cmd_text == "stopll":
        if not is_authorized(user_id, chat_id): return
        if chat_id in running_loops: running_loops[chat_id].clear()
        return await update.message.reply_text("🛑 **EMERGENCY SHUTDOWN INITIATED**")

    
    for cmd in MESSAGES.keys():
        if cmd_text == f"stop{cmd}":
            if not is_authorized(user_id, chat_id): return
            if running_loops.get(chat_id, {}).get(cmd): running_loops[chat_id][cmd] = False
            return await update.message.reply_text(f"{MESSAGES[cmd]['off']}", parse_mode="Markdown")

    
    for cmd in MESSAGES.keys():
        if cmd_text.startswith(cmd):
            if not is_authorized(user_id, chat_id): return await update.message.reply_text("❌ **ACCESS DENIED**")
            target = get_target(update, args)
            if not target:
                return await update.message.reply_text(
                    f"**❌ INVALID USAGE**\n"
                    f"**Usage:** `{prefix}{cmd} <name>`\n"
                    f"**Example:** `{prefix}{cmd} John`\n"
                    f"**Or:** Reply to someone with `{prefix}{cmd}`",
                    parse_mode="Markdown")
            if running_loops.get(chat_id, {}).get(cmd):
                return await update.message.reply_text(f"⚠️ `{prefix}{cmd}` **IS ALREADY RUNNING ON THIS TARGET**")
            asyncio.create_task(run_loop(update, context, cmd, target))
            return

    
    await update.message.reply_text(f"❌ **UNKNOWN COMMAND**\nUse `{prefix}ncmenu` to see all commands", parse_mode="Markdown")

async def main():
    print("[SYSTEM] DEPLOYING SIREN UNITS...")
    for i, token in enumerate(BOT_TOKENS):
        try:
            app = Application.builder().token(token).build()
            app.add_handler(MessageHandler(filters.TEXT, handle_message))
            await app.initialize()
            await app.start()
            await app.updater.start_polling(allowed_updates=Update.ALL_TYPES)
            print(f"[UNIT {i+1}] ONLINE")
        except Exception as e:
            print(f"[UNIT {i+1} FAILED] {e}")
    print("[SYSTEM] ALL UNITS ONLINE. WAITING FOR COMMANDS...")
    await asyncio.Event().wait()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"[FATAL] {e}")
        traceback.print_exc()
    input("\nPress Enter to exit...")
