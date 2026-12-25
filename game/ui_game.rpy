################################################################################
## GIAO DIỆN RIÊNG CỦA TRÒ CHƠI
################################################################################

## ---- Chữ trên nền đen (chương đệm, nhật ký máy) -------------------------------
screen say_log(who, what):
    fixed:
        text what id "what"
style log_text is default:
    align (.5, .46)
    xmaximum 1300
    textalign .5
    line_leading 10

## ---- Thẻ chương ----------------------------------------------------------------
screen chapter_card(num, title):
    zorder 50
    add "black"
    add "images/black_sun_logo.webp" at card_sun
    vbox:
        align (.5, .52)
        at card_in
        text num font UIF size 36 color C_CYAN xalign .5
        text title font UIF size 92 color "#f1ede4" xalign .5 textalign .5 xmaximum 1500
transform card_sun:
    subpixel True
    align (.5, .5) alpha .13 rotate 0 rotate_pad False
    linear 60 rotate 90
transform card_in:
    alpha 0.0
    linear .7 alpha 1.0

label card(num, title):
    window hide
    $ hud_on = False
    show screen chapter_card(num, title)
    with med
    pause 2.2
    hide screen chapter_card
    return

## ---- HUD: túi đồ -----------------------------------------------------------------
screen hud():
    zorder 90
    if hud_on and not renpy.get_screen("bag") and not main_menu:
        textbutton "Túi  [len(items)]/13":
            style "hud_button"
            action Show("bag")
            alt "Mở túi đồ"
init python:
    config.overlay_screens.append("hud")

style hud_button:
    xalign 1.0 xoffset -36 ypos 28
    padding (26, 10, 26, 10)
    background Solid("#0b0a0fd9")
    hover_background Solid("#d9d4cb")
style hud_button_text:
    font UIF size 30 color C_BONE hover_color "#0b0a0f"

screen bag():
    modal True
    zorder 95
    default cur = (items[-1] if items else None)
    add Solid("#060509f2")
    text "Trong túi" font UIF size 72 color "#f1ede4" pos (110, 70)
    grid 5 3:
        pos (110, 200) spacing 16
        for i in range(1, 14):
            button:
                xysize (190, 190)
                background Solid("#17151c")
                hover_background Solid("#34323b")
                selected_background Solid("#2b4a4e")
                selected cur == i
                sensitive i in items
                action SetScreenVariable("cur", i)
                if i in items:
                    add "images/items/item%d.png" % i align (.5, .5) zoom .85
                else:
                    text "[i]" font UIF size 44 color "#34323b" align (.5, .5)
        null
        null
    if cur:
        vbox:
            pos (1220, 210) xsize 590 spacing 22
            add "images/items/item%d.png" % cur zoom 1.5 xalign 0.0
            text DOORS[cur][1] font UIF size 50 color "#f1ede4"
            text DOORS[cur][2] size 29 color "#c9c4bd" line_leading 6
            if truth_known:
                text DOORS[cur][3] size 29 color C_CYAN line_leading 6
    else:
        text "Chưa có gì cả." size 32 color "#a19da6" pos (1220, 220)
    textbutton "Đóng" style "hud_button" action Hide("bag") yalign 1.0 yoffset -50
    key "game_menu" action Hide("bag")

## ---- Nhặt vật phẩm ------------------------------------------------------------------
screen item_get(n):
    modal True
    zorder 60
    add Solid("#050408e0")
    add "images/items/item%d.png" % n at item_pop
    vbox:
        xalign .5 ypos 690 spacing 12
        at card_in
        text "MÓN ĐỒ THỨ [len(items)]" font UIF size 34 color C_CYAN xalign .5
        text DOORS[n][1] font UIF size 68 color "#f1ede4" xalign .5
        text DOORS[n][2] size 30 color "#c9c4bd" xalign .5 textalign .5 xmaximum 1100
    button:
        xysize (1920, 1080)
        background None
        action Return()
        alt "Nhặt lên"
    key "dismiss" action Return()
transform item_pop:
    subpixel True
    align (.5, .36) zoom 1.6 alpha 0.0
    easeout .7 zoom 2.1 alpha 1.0
    block:
        ease 2.0 yoffset -10
        ease 2.0 yoffset 6
        repeat

label pick(n):
    window hide
    $ items.append(n)
    play sound "audio/item.wav"
    call screen item_get(n) with med
    return

## ---- Mặt nạ: chọn xem ai sẽ trả lời ---------------------------------------------------
## Dùng: menu (screen="mask_choice"):  "lời thoại" (mask="child"):
define MASKS = {
    "child": ("ĐỨA TRẺ", "#f1ede4", Transform("images/maze/ken_child_clean_neutral.png", crop=(304, 84, 248, 192), zoom=1.3)),
    "cop": ("CẢNH SÁT", "#8cc4ff", Transform("images/chara/expr/cop_determined.webp", crop=(300, 30, 240, 184), zoom=1.3, matrixcolor=SaturationMatrix(.12))),
    "beast": ("QUÁI VẬT", "#ffc83d", Transform("images/maze/ken_wolf_growl.png", crop=(294, 18, 248, 192), zoom=1.3)),
}
screen mask_choice(items):
    modal True
    add Solid("#050408b8")
    text "Đeo chiếc mặt nạ nào?" font UIF size 50 color "#f1ede4" xalign .5 ypos 96
    hbox:
        xalign .5 ypos 190 spacing 34
        for it in items:
            $ nm, col, pic = MASKS[it.kwargs["mask"]]
            button:
                xysize (500, 600)
                padding (0, 0)
                background Solid("#0f0e13")
                hover_background Solid("#d9d4cb")
                action it.action
                alt "[nm]: [it.caption]"
                at mask_card
                vbox:
                    spacing 0
                    fixed:
                        xysize (500, 260)
                        add Solid("#26242c")
                        add pic xalign .5 yalign 1.0
                    null height 24
                    text nm font UIF size 40 color col hover_color "#0b0a0f" xpos 34
                    null height 10
                    text it.caption size 28 color C_BONE hover_color "#0b0a0f" xpos 34 xmaximum 432 line_leading 5
transform mask_card:
    on show:
        alpha 0.0 yoffset 40
        easeout .4 alpha 1.0 yoffset 0
    on hover:
        easeout .15 yoffset -10
    on idle:
        easeout .15 yoffset 0

## ---- Phòng tròn 13 cánh cửa ---------------------------------------------------------------
init python:
    def door_rect(i):
        """Toạ độ cửa trên ảnh nền 960x540 (khớp với tools/art/bg.js)."""
        x = 480 + (i - 7) * 72
        t = (x - 480) / 435.0
        s, h = 1 + .85 * t * t, 232 + 4 * t * t
        H = 112 * s
        bot = h + 110 * s
        return (int(x - 29), int(bot - H - 10), 58, int(H + 16))

    def door_img(i, mode):
        return Transform("images/bg/hub%d%s.png" % (hub_stage(), mode), crop=door_rect(i), zoom=2.0)

screen hub_select():
    default hov = 0
    for i in range(1, 14):
        $ r = door_rect(i)
        $ done = i in opened
        $ locked = (i == 13 and len(opened) < 12)
        if done:
            add door_img(i, "_open") pos (r[0] * 2, r[1] * 2)
        imagebutton:
            pos (r[0] * 2, r[1] * 2)
            idle door_img(i, "_open" if done else "")
            hover door_img(i, "_open" if done else "" if locked else "_hover")
            focus_mask None
            action (NullAction() if done else Return(i))
            hovered SetScreenVariable("hov", i)
            unhovered SetScreenVariable("hov", 0)
            alt ("Cửa %d: %s" % (i, DOORS[i][0]))
    vbox:
        xalign .5 ypos 868 spacing 2
        if hov:
            text "CỬA [hov]" font UIF size 34 color (C_CYAN if hov not in opened else "#8a8792") xalign .5
            if hov == 13 and len(opened) < 12:
                text "Bị xích lại. Còn [12 - len(opened)] cánh cửa chưa mở." font UIF size 48 color "#c9c4bd" xalign .5
            elif hov in opened:
                text "Đã mở. Bên trong chỉ còn bóng tối." font UIF size 48 color "#8a8792" xalign .5
            else:
                text DOORS[hov][0] font UIF size 58 color "#f1ede4" xalign .5
        else:
            text "[len(opened)] / 13" font UIF size 34 color C_CYAN xalign .5
            text "Chọn một cánh cửa" font UIF size 48 color "#c9c4bd" xalign .5

## ---- Cửa 1: điểm chạm trong nhà -------------------------------------------------------------
screen hotspots(spots, seen):
    ## spots: (key, x, y, w, h, nhãn)
    default tip = "Nhìn quanh căn nhà"
    for s in spots:
        button:
            pos (s[1], s[2]) xysize (s[3], s[4])
            background None
            hover_background Frame(Solid("#7fe3ea33"), 0, 0)
            action Return(s[0])
            hovered SetScreenVariable("tip", s[5])
            unhovered SetScreenVariable("tip", "Nhìn quanh căn nhà")
            alt s[5]
            if s[0] not in seen:
                add Transform("images/maze/spirit_orb_bright.png", zoom=.16) align (.5, .5) at pulse
    frame:
        style "tipbar"
        text tip style "tipbar_text"
transform pulse:
    ease .9 alpha 1.0
    ease .9 alpha .25
    repeat
style tipbar:
    background Solid("#0b0a0fe6")
    xalign .5 yalign 1.0 yoffset -70
    padding (44, 16, 44, 16)
style tipbar_text:
    font UIF size 38 color "#f1ede4"

## ---- Cửa 4: phụ đề loạn xạ --------------------------------------------------------------------
screen subtitles(lines):
    modal True
    default t0 = 0
    text "Chỉ một câu là lời thật. Bắt lấy nó." font UIF size 40 color "#c9c4bd" xalign .5 ypos 60
    for n, (key, line) in enumerate(lines):
        textbutton line:
            style "sub_button"
            action Return(key)
            at sub_float(180 + (n % 2) * 760, 170 + n * 118, 1.7 + n * .55, 120 - n * 14)
transform sub_float(x, y, t, d):
    subpixel True
    pos (x, y)
    parallel:
        ease t xoffset d
        ease t xoffset -d
        repeat
    parallel:
        alpha 1.0
        pause (t * 1.3)
        alpha .15
        pause .09
        alpha 1.0
        repeat
style sub_button:
    background Solid("#000000cc")
    hover_background Solid("#d9d4cb")
    padding (26, 14, 26, 14)
style sub_button_text:
    font UIF size 44 kerning 2 color "#ffe98a" hover_color "#0b0a0f"

## ---- Cửa 5: tủ hồ sơ ----------------------------------------------------------------------------
screen cabinet(opened_dr):
    modal True
    add Solid("#0504088c")
    text "Hàng ngàn ngăn kéo. Một ngăn mang số của cậu." font UIF size 40 color "#c9c4bd" xalign .5 ypos 70
    grid 5 4:
        xalign .5 ypos 160 spacing 14
        for num in (407, 112, 88, 230, 51, 319, 666, 24, 190, 275, 99, 131, 540, 13, 72, 310, 8, 201, 163, 45):
            button:
                xysize (250, 150)
                background Solid("#2b2a33" if num not in opened_dr else "#0b0a0f")
                hover_background Solid("#57545e")
                action Return(num)
                alt "Ngăn kéo số %03d" % num
                frame:
                    background Solid("#d9d4cb")
                    align (.5, .32) padding (18, 4, 18, 4)
                    text "%03d" % num font VCR size 30 color "#0b0a0f"
                add Solid("#8a8792", xysize=(80, 10)) align (.5, .8)

## ---- Cửa 6: đứng yên --------------------------------------------------------------------------------
screen grabbing():
    modal True
    default g = 3.0
    ## Vùng vẫy càng nhiều, tay nắm càng chặt. Buông ra thì chúng cũng buông.
    timer .1 repeat True action If(g <= 0, Return(True), SetScreenVariable("g", g - .06))
    button:
        xysize (1920, 1080) background None
        action [SetScreenVariable("g", min(6.0, g + .7)), Play("sound", "audio/quake.wav")]
        alt "Giật chân ra"
    for n in range(int(g) + 1):
        add Solid("#0b0a0f", xysize=(1920, 34 + n * 14)) yalign 1.0 alpha .5
    vbox:
        xalign .5 ypos 90 spacing 16
        text "Những bàn tay siết lấy chân cậu" font UIF size 54 color "#f1ede4" xalign .5
        text ("Càng giật, chúng càng siết." if g > 3.0 else "..." if g > 1.5 else "Chúng đang buông ra.") size 30 color "#c9c4bd" xalign .5
        bar value g range 6.0 xsize 700 xalign .5
    textbutton "Giật mạnh!":
        style "hud_button" xalign .5 ypos 700 xoffset 0
        action [SetScreenVariable("g", min(6.0, g + .7)), Play("sound", "audio/quake.wav")]

## ---- Cửa 8: bàn điều khiển ------------------------------------------------------------------------------
screen control_panel(dose):
    modal True
    frame:
        background Solid("#0b0a0fee")
        xalign .5 yalign .86 padding (60, 34, 60, 34)
        vbox:
            spacing 24
            text "LIỀU LƯỢNG  [dose]%" font UIF size 44 color (C_CYAN if dose < 100 else C_RED) xalign .5
            bar value dose range 200 xsize 1050 xalign .5
            hbox:
                spacing 24 xalign .5
                for key, cap in (("up", "TĂNG"), ("down", "GIẢM"), ("stop", "NGẮT")):
                    textbutton cap style "panel_button" action Return(key)
                if dose >= 130:
                    textbutton "ĐẬP VỠ KÍNH" style "panel_button" action Return("break") text_color C_RED
style panel_button:
    background Solid("#34323b") hover_background Solid("#d9d4cb")
    padding (44, 18, 44, 18)
style panel_button_text:
    font UIF size 38 color C_BONE hover_color "#0b0a0f"

## ---- Cửa 9: bàn tiệc -----------------------------------------------------------------------------------------
screen feast(eaten):
    modal True
    text ("Bụng cậu réo lên." if not eaten else "Ngon. Ngon quá." if len(eaten) < 3 else "NỮA.") font UIF size 60 color "#f1ede4" xalign .5 ypos 80
    hbox:
        xalign .5 yalign .62 spacing 30
        for key, cap in (("gear", "Bánh răng chấm dầu đen"), ("meat", "Miếng thịt còn ấm"), ("bolt", "Bát súp đinh ốc"), ("bone", "Khúc xương ai bỏ dở")):
            button:
                xysize (370, 190)
                background Solid("#0f0c0cee") hover_background Solid("#d9d4cb") insensitive_background Solid("#0a0808aa")
                sensitive key not in eaten
                action Return(key)
                text (cap if key not in eaten else "Đĩa trống") font UIF size 35 color C_BONE hover_color "#0b0a0f" insensitive_color "#57545e" align (.5, .5) textalign .5

## ---- Cửa 12: cào xé -----------------------------------------------------------------------------------------------
screen clawing(marks, hint):
    modal True
    for x, y, a in marks:
        add Transform("clawmark", pos=(x, y), anchor=(.5, .5), rotate=a)
    text hint font UIF size 44 color "#f1ede4" xalign .5 ypos 60
    button:
        xysize (1920, 860) background None
        action Function(claw_hit)
        alt "Vung móng vuốt"
    if len(marks) >= 3:
        textbutton "Dừng tay":
            style "hud_button" xalign .5 xoffset 0 ypos 900
            action Return("stop")
init python:
    def claw_hit():
        x, y = renpy.get_mouse_pos()
        return (x, y, renpy.random.randint(-30, 30))
init python:
    def _clawmark():
        """Bốn vệt xiên, thuôn hai đầu, ghép từ những lát mỏng."""
        f = Fixed(xysize=(300, 340))
        for i in range(4):
            top, n = 20 + abs(i - 1.5) * 22, 30
            for j in range(n):
                w = int(3 + 13 * (1 - abs(j - n / 2.2) / (n / 1.7)))
                h = (300 - abs(i - 1.5) * 44) / n
                f.add(Transform(Solid("#a3182b"), xysize=(w, int(h) + 1), pos=(int(40 + i * 56 + (n - j) * 2 - w / 2), int(top + j * h))))
        return f
image clawmark = _clawmark()

## ---- 13 mảnh gương --------------------------------------------------------------------------------------------------------
init python:
    def shard_pos(n):
        import math
        a = math.radians((n - 1) * 27.7 - 90)
        return (int(960 + 660 * math.cos(a)), int(575 + 370 * math.sin(a)))

screen shards(seen):
    modal True
    text "Ghép lại những gì cậu đã nhặt" font UIF size 50 color "#17151c" xalign .5 ypos 40
    for n in range(1, 14):
        button:
            anchor (.5, .5)
            pos shard_pos(n)
            xysize (190, 190)
            background (Solid("#17151c") if n not in seen else Solid("#a9d9de"))
            hover_background Solid("#57545e")
            sensitive n not in seen
            action Return(n)
            alt DOORS[n][1]
            add "images/items/item%d.png" % n align (.5, .5) zoom .85
    text "[len(seen)]/13" font VCR size 60 color "#17151c" align (.5, .52)

## ---- Danh sách kết thúc ------------------------------------------------------------------------------------------------------
screen endings_list():
    tag menu
    use game_menu("Những cái tên", scroll="viewport"):
        vbox:
            spacing 30
            for key, name, desc in ENDINGS:
                vbox:
                    if key in (persistent.endings or ()):
                        text name font UIF size 50 color "#f1ede4"
                        text desc size 28 color "#c9c4bd"
                    else:
                        text "???" font UIF size 50 color "#57545e"
                        text "Chưa ai gọi cậu bằng cái tên này." size 28 color "#57545e"

screen ending_card(name, desc):
    default ok = False
    modal True
    zorder 60
    add "black"
    add "images/black_sun_logo.webp" at card_sun
    vbox:
        align (.5, .5) spacing 20
        at card_in
        text "KẾT THÚC" font UIF size 36 color C_CYAN xalign .5
        text name font UIF size 110 color "#f1ede4" xalign .5
        text desc size 34 color "#c9c4bd" xalign .5
    timer 1.5 action SetScreenVariable("ok", True)
    if ok:
        button:
            xysize (1920, 1080) background None action Return() alt "Tiếp tục"
        key "dismiss" action Return()
