"""Mark the live captures used to reproduce findings from the earlier build."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[2]
tech = root / 'technical/revalidation'
sources = root / 'evidence/screenshots/original'
out = sources.parent / 'annotated'
verdicts = json.loads((tech / 'live-verdicts.json').read_text())
# Each box refers to original image pixels, before adding the legend.
regions = {
    1: ('home-min-check', (2, 22, 394, 116), 'At 400 px, Chats has no primary navigation control.'),
    2: ('cron-chat', (573, 345, 1494, 406), 'One schedule asterisk is missing. The italic span continues for 145 characters.'),
    3: ('clamped-message', (715, 58, 1111, 176), 'Clicking this faded message opens the editor. Escape cancels.'),
    4: ('agents', (282, 177, 1438, 283), 'The only agent ends at the chevron near the middle of the panel.'),
    5: ('tool-labels', (589, 199, 708, 224), 'The text spans 153 px inside a 107 px box.'),
    6: ('model-menu', (936, 174, 1015, 202), 'The selected model gets 67 px for 163 px of text.'),
    7: ('jump-pill-table', (717, 464, 843, 507), 'The jump control intersects the bottom row of the table.'),
    8: ('chat-list-hidden', (3, 89, 204, 145), 'Chats is selected. At 1023 px, selecting it again opens the missing chat list.'),
    9: ('matrix-compact-connections', (236, 289, 762, 478), 'The paired app columns still truncate their descriptions.'),
    10: ('link-appearance', (758, 302, 792, 330), 'The resting link has the surrounding text color and no underline.'),
    11: ('appearance-header', (442, 5, 1263, 193), 'The scrolling settings content begins 191 px below the top.'),
    12: ('appearance', (995, 287, 1244, 610), 'Dark, Comfortable and Default each use a different selected treatment.'),
    13: ('new-agent', (734, 681, 969, 746), 'New Agent footer. Compare the New Routine and Add MCP captures in the recheck.'),
    14: ('palette-measured', (488, 55, 1037, 381), 'The 62 options occupy 2,205 px in a 320 px list.'),
    15: ('palette', (500, 216, 638, 309), 'The palette uses Capabilities and Messaging for routes labeled differently in navigation.'),
    16: ('pet-section', (470, 476, 1240, 573), 'The adoption explanation starts without a heading above Choose a pet.'),
    17: ('chat-right-click', (237, 530, 498, 698), 'The submenu triggers use 12 px type in 24 px rows alongside taller actions.'),
    19: ('agents-keyboard', (6, 189, 194, 247), 'Navigation receives focus after four page actions. The keyboard trace records the order.'),
    21: ('baseline', (452, 158, 528, 198), 'The Add control beside Agents measures 18 × 18 px.'),
    22: ('library', (278, 18, 1220, 150), 'Library goes directly from the title to the tabs. Compare the Plugins page header.'),
    23: ('advanced-settings', (1037, 616, 1241, 661), 'The shortcut field has 191 px inside for 249 px of text.'),
    24: ('appearance-scrolls', (468, 589, 1249, 813), 'The pet grid has 1,372 px of content in a nested 288 px scroller.'),
    25: ('conversation-top', (567, 240, 985, 378), 'Rendering Check is a 16.1 px heading above the body list.'),
    26: ('voice-menu', (386, 471, 796, 785), 'The voice popup extends left of the microphone and exposes configuration keys.'),
    27: ('conversation-code', (573, 353, 1491, 408), 'The code line extends 1,848 px inside 882 px without a resting overflow cue.'),
    28: ('native-fullscreen', (2, 1, 199, 102), 'In verified macOS full screen the Search control still starts at y = 59 px.'),
    29: ('appearance', (1008, 283, 1244, 401), 'These appearance and spacing choices recur in the expanded controls.'),
    30: ('draft-resize', (234, 424, 759, 444), 'The editor ends at y = 440 px. The caret starts below it at y = 460.3 px.'),
    33: ('telegram-guide-hover', (1220, 590, 1320, 673), 'The BotFather link shows Open docs on hover and has an empty accessible name.'),
    34: ('skills', (786, 484, 1470, 729), 'The section headings and surrounding document paragraphs both use 14 px type.'),
    38: ('quarter-tile-current', (3, 533, 956, 616), 'Top Left macOS tiling produced a 620 px window, taller than half the 1080 px display.'),
    39: ('read-tool-box', (578, 379, 1483, 467), 'The output has 704 px of content inside an 80 px scroller.'),
    41: ('voice-roles', (393, 582, 788, 664), 'The unavailable radio is followed by a non-disabled explanation menu item.'),
}
regions.update({
    18: ('mode-light-plugins-ready',(793,263,964,289),'Both 12 px links measure 2.80:1 in Mono Light.'),
    32: ('mode-dark-messaging-icons',(296,278,416,392),'Slack measures 1.34:1 on its tile and Matrix measures 1.08:1.'),
    35: ('mode-skills-width-1024',(755,141,891,173),'The placeholder spans 185 px in a 126 px input.'),
    37: ('mode-empty-connections',(276,272,1442,442),'The Connections empty state offers Clear all. Compare the other three captured routes.'),
    44: ('mode-theme-grid-classic',(473,307,720,458),'Classic Hermes moved from the ninth slot to the first after selection.'),
    45: ('mode-classic-theme-applied',(14,53,49,91),'The logo badge stays RGB 0,0,242 after applying the gold-on-navy theme.'),
    46: ('mode-advanced-chat-wide',(561,17,713,46),'The 144 px tab label clips 159.2 px of text.'),
    48: ('mode-classic-settings-wide',(89,419,212,448),'Passwords & Logins needs 121 px in its 114 px label box.'),
})
for number, item in json.loads((tech/'remaining-results.json').read_text()).items():
    regions[int(number)] = (item['sources'][0], tuple(item['region']), item['caption'])
assert {int(k) for k, row in verdicts.items() if row[0] == 'Reproduced'} == set(regions)
records = {}
font_path = '/System/Library/Fonts/Supplemental/Arial.ttf'
for n, (source, box, note) in regions.items():
    issue = f'ISSUE-{n:03}'
    src = 'R3-' + source + '.png'
    dst = 'R3-' + issue + '-annotated.png'
    with Image.open(sources / src) as original:
        w, h = original.size
        assert 0 <= box[0] < box[2] < w and 0 <= box[1] < box[3] < h, (n, box, original.size)
        sheet = Image.new('RGB', (w+48, h+94), '#181b22')
        sheet.paste(original, (24,70))
        draw = ImageDraw.Draw(sheet)
        small = ImageFont.truetype(font_path,15)
        while draw.textlength(note, font=small)>w-5:
            small = ImageFont.truetype(font_path,small.size-1)
        draw.text((24,8),f'{issue}   |   0.23.6+1294   |   {w} × {h}',font=ImageFont.truetype(font_path,15),fill='white')
        draw.text((24,31),note,font=small,fill='#ffc5c5')
        left, top, right, bottom = box[0]+24, box[1]+70, box[2]+24, box[3]+70
        draw.rectangle((left,top,right,bottom),outline='#ff4545',width=2)
        draw.ellipse((left-18,top-9,left,top+9),fill='#a81722',outline='white')
        draw.text((left-9,top),'1',anchor='mm',font=ImageFont.truetype(font_path,11),fill='white')
        sheet.save(out / dst)
    records[issue] = {'file':dst,'source':src,'region':box,'caption':note}
(tech / 'annotated-rechecks.json').write_text(json.dumps(records,indent=2)+'\n')
print(len(records),'fresh current-build annotations')
