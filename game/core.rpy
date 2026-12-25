################################################################################
## LÕI: nhân vật, hình ảnh, hiệu ứng, trạng thái
################################################################################

## ---- Trạng thái -------------------------------------------------------------
default opened = []                 # thứ tự các cánh cửa đã mở
default items = []                  # vật phẩm đã nhặt
default masks = {"child": 0, "cop": 0, "beast": 0}
default ken_form = "clean"          # clean -> dirty -> mutating -> shadow
default truth_known = False
default hud_on = False
default ken_name = "Cậu bé"
default spirit_name = "Đốm sáng"
default persistent.endings = set()
default persistent.reduce_fx = False
default persistent.warned = False

define VCR = "fonts/BetterVCR.ttf"
define UIF = "fonts/BarlowCondensed-SemiBold.ttf"
define C_BONE = "#e4dfd8"
define C_CYAN = "#7fe3ea"
define C_PURPLE = "#b47bff"
define C_RED = "#ff4a5e"
define C_GOLD = "#ffc83d"

## ---- Dữ liệu 13 cánh cửa và 13 vật phẩm -------------------------------------
## (tên cửa, tên vật phẩm, lời của đứa trẻ, sự thật)
define DOORS = {
    1: ("Bức ảnh gia đình trống mặt", "Mảnh báo cáo bị xé", "Một tờ giấy rách, có tên mình trên đó. Chắc là bài kiểm tra bị điểm kém.", "Báo cáo nhiệm vụ cuối cùng. Người ký: Ken. Cấp dưới đi cùng: Flint."),
    2: ("Lớp học không có tiếng chuông", "Chiếc la bàn hỏng", "Cái kim cứ quay vòng vòng. Nó cũng đi lạc giống mình.", "Hai mũi thuốc mê, một chiếc xe bịt kín. Không ai biết căn cứ nằm ở hướng nào."),
    3: ("Tấm gương quay ngược", "Mảnh gương vỡ", "Trong mảnh gương có một con mắt màu vàng. Không phải mắt mình đâu nhé.", "Lần đầu tiên anh thấy cơ thể mình thay đổi trong tấm kính phòng giam."),
    4: ("Cuộc trò chuyện bị cắt tiếng", "Chiếc thìa gãy", "Thìa gãy thì ăn súp kiểu gì bây giờ?", "Bát súp sau ca trực. Flint luôn múc cho anh trước."),
    5: ("Hồ sơ số 013", "Chiếc kính nứt", "Đeo vào thì mọi thứ vỡ làm đôi. Đau mắt lắm.", "Chúng xóa sạch hồ sơ của hai người. Với thế giới, họ chưa từng tồn tại."),
    6: ("Cơn mưa hóa chất", "Ống nghiệm có giọt nước", "Nước trong veo. Nó mát, và nó không đâm mình.", "Flint dùng chút ma thuật cuối cùng để pha loãng chất độc trong máu anh."),
    7: ("Nhà hát rối và nụ cười", "Chiếc mặt nạ cười", "Nó cười mà sao mình muốn khóc quá.", "Nụ cười Flint đeo lên mỗi ngày trong phòng giam, để anh tin rằng mọi chuyện sẽ ổn."),
    8: ("Ống kính quan sát", "Sợi xích sắt", "Nặng quá. Ai lại đi xích người ta chứ?", "Phòng lạnh âm mười độ, để kìm lại thứ đang lớn lên trong anh."),
    9: ("Bữa tiệc rỉ sét", "Vỏ đạn rỗng", "Cái cốc bé xíu bằng vàng! Nó có mùi khét.", "Viên đạn cuối cùng của cuộc phục kích. Anh đã bắn trượt."),
    10: ("Tiếng hú trong lồng ngực", "Trái tim bằng đá", "Nó lạnh ngắt. Nhưng để tay lên lại thấy yên lòng.", "Khoảnh khắc anh chọn sức mạnh thay cho nhân tính."),
    11: ("Lồng chim đẫm máu", "Chiếc lông vũ dính máu", "Mình không làm nó đau đâu. Thật mà.", "Những người bị bắt cóc. Anh đến để cứu họ, và không cứu được ai."),
    12: ("Căn phòng đối diện", "Phù hiệu dính máu", "Có chữ trên này. F... L... Mình không đọc nổi nữa.", "Phù hiệu của Flint. Anh đã xé nó khỏi ngực cậu ấy."),
    13: ("Cái tên vay mượn", "Viên pha lê ấm áp", "Nó ấm. Nó đập nhè nhẹ trong tay mình.", "Trái tim của Flint."),
}

init python:
    def ken_stage():
        n = len(store.opened)
        return "clean" if n < 3 else "dirty" if n < 6 else "mutating" if n < 9 else "shadow"

    def hub_stage():
        n = len(store.opened)
        return 1 if n < 4 else 2 if n < 9 else 3

    def wear(m):
        """Đeo một chiếc mặt nạ: đứa trẻ, cảnh sát hoặc quái vật."""
        store.masks[m] += 1

    def dominant_mask():
        return max(("child", "cop", "beast"), key=lambda k: store.masks[k])

    def fx(kind, snd=None):
        """Hiệu ứng mạnh; tự dịu lại khi bật 'Giảm chớp / rung'."""
        if snd:
            renpy.sound.play("audio/%s.wav" % snd)
        soft = persistent.reduce_fx
        if kind == "white":
            renpy.with_statement(Dissolve(.6) if soft else Fade(.05, .06, .7, color="#fff"))
        elif kind == "red":
            renpy.with_statement(Dissolve(.6) if soft else Fade(.04, .05, .6, color="#8e1420"))
        elif kind == "shake":
            renpy.with_statement(None if soft else hpunch)
        elif kind == "quake":
            renpy.with_statement(None if soft else vpunch)
        elif kind == "pixel":
            renpy.with_statement(Dissolve(.6) if soft else Pixellate(.7, 6))

    def reach_ending(key):
        persistent.endings = set(persistent.endings or ()) | {key}
        renpy.save_persistent()

    renpy.music.register_channel("amb", "sfx", loop=True)

define ENDINGS = [
    ("child", "KEN, MƯỜI TUỔI", "Có những người chọn ở lại trong vườn hoa giấy."),
    ("cop", "QUÁI VẬT CỦA CÔNG LÝ", "Hình hài mới. Lời thề cũ."),
    ("beast", "KẺ KHÔNG CẦN TÊN", "Thứ bước ra khỏi đống đổ nát không ngoái lại."),
    ("silence", "TÔI... LÀ KEN SAO?", "Không ai trả lời. Vũng nước lặng đi."),
    ("loop", "MÊ CUNG VÔ TẬN", "Cậu không muốn tỉnh lại. Mê cung rất vui lòng."),
]

## ---- Nhân vật ----------------------------------------------------------------
define narrator = Character(None, what_color="#d6d1ca")
define think = Character(None, what_color="#a8a4ae", what_prefix="{i}", what_suffix="{/i}")
define k = Character("ken_name", dynamic=True, image="ken", who_color="#f1ede4")
define tl = Character("spirit_name", dynamic=True, image="tl", who_color=C_CYAN, what_color="#c9f3f6")
define tl_bad = Character("T1nh l—nh", who_color="#e05ab0", what_color="#efb4da", what_font=UIF, what_size=38, what_kerning=5)
define ken = Character("Ken", who_color="#e89a4a")
define kc = Character("Ken", kind=ken, image="kencop")       # Ken cảnh sát:    kc smile "..."
define kt = Character("Ken", kind=ken, image="kentort")      # Ken bị tra tấn:  kt angry "..."
define kw = Character("Ken", kind=ken, image="wolf")         # Ken sau đột biến: kw sad "..."
define flint = Character("Flint", who_color="#8cc4ff", what_color="#e3efff")
define fc = Character("Flint", kind=flint, image="flintcop")
define fp = Character("Flint", kind=flint, image="flintpris")
define fs = Character("Flint", kind=flint, image="flintsoul")
define fm = Character("Flint", kind=flint, image="flintmon")     # Flint quái vật: fm pained "..."
## Đổi nét mặt ngay trong câu thoại thì chuyển mềm.
define config.say_attribute_transition = Dissolve(.2)
define bs = Character("Kẻ áo choàng đen", who_color=C_PURPLE, what_color="#ddcdf5")
define beast = Character("Giọng nói trong lồng ngực", who_color=C_RED, what_color="#ffc9cf")
define puppet = Character("Những con rối", who_color="#c9a878")
define voice_q = Character("Giọng nói trên bảng", who_color="#a8b8a8")
define log = Character(None, screen="say_log", what_style="log_text", what_font=UIF, what_size=42, what_kerning=2, what_color="#cfe9ea", what_slow_cps=45)
define blackt = Character(None, screen="say_log", what_style="log_text", what_size=36, what_color="#e4dfd8", what_slow_cps=40)

## ---- Hình ảnh ----------------------------------------------------------------
init python:
    for _n in ("starting_room corridor door1_family_house door2_classroom door3_mirror_room door4_diner door5_archive "
               "door6_chem_rain door7_theater door8_observation door9_rust_feast door10_white_void door11_birdcage "
               "door12_mist_room door13_final_chair hub1 hub2 hub3").split():
        renpy.image("bg " + _n, Transform("images/bg/%s.png" % _n, zoom=2.0))
    for _n in "lab_cell lab_ruined police_office rooftop_night hideout rain_street".split():
        renpy.image("bg " + _n, Transform("images/bg/%s.webp" % _n, size=(1920, 1080)))

    def _spr(path, z, y, **kw):
        return Fixed(Transform(path, zoom=z, xalign=.5, ypos=y, **kw), xysize=(1080, 1080))

    ## Ken trong mê cung: hình dạng đổi theo số cửa đã mở, nét mặt theo cảm xúc.
    ## (tên cảm xúc, tên tương ứng trên khuôn mặt sói)
    KEN_FACES = (("neutral", "neutral"), ("smile", "smile"), ("surprised", "surprised"), ("confused", "confused"),
                 ("sad", "sad"), ("crying", "pained"), ("scared", "horrified"), ("anxious", "confused"),
                 ("determined", "determined"), ("angry", "growl"), ("uncanny", "uncanny"), ("wild", "feral"),
                 ("normal", "neutral"), ("cold", "determined"))     # hai tên cũ, giữ cho các bản lưu cũ
    for _e, _w in KEN_FACES:
        _c = {"normal": "neutral", "cold": "determined"}.get(_e, _e)
        renpy.image(("ken", _e), ConditionSwitch(
            "ken_form == 'clean'", _spr("images/maze/ken_child_clean_%s.png" % _c, 1.0, 215),
            "ken_form == 'dirty'", _spr("images/maze/ken_child_dirty_%s.png" % _c, 1.0, 190),
            "ken_form == 'mutating'", _spr("images/maze/ken_child_mutating_%s.png" % _c, 1.0, 120),
            "True", _spr("images/maze/ken_wolf_%s.png" % _w, 1.127, 60)))

    ## Các nhân vật có bộ biểu cảm riêng: show <tag> [biến thể] <cảm xúc>
    ## (kencop và flintcop: "real" = thực tại, "memory" = hồi ức nhạt màu)
    def _faces(tag, key, zoom, y, names, default, variants=()):
        for e in names.split():
            p = "images/chara/expr/%s_%s.webp" % (key, e)
            for v, m in (variants or ((None, None),)):
                kw = dict(matrixcolor=m) if m else {}
                base = (tag, v) if v else (tag,)
                renpy.image(base + (e,), _spr(p, zoom, y, **kw))
                if e == default:
                    renpy.image(base, _spr(p, zoom, y, **kw))

    _faces("kencop", "cop", 1.12, 70, "neutral smile surprised confused sad pained shocked anxious determined angry uncanny feral",
           "neutral", (("real", None), ("memory", SaturationMatrix(.55))))
    _faces("mirrorcop", "cop", .92, 90, "neutral smile sad pained shocked determined feral", "smile",
           (("gray", SaturationMatrix(0.0) * BrightnessMatrix(-.05)),))
    _faces("kentort", "tort", 1.12, 70, "neutral sad pained shocked scared growl angry fierce enraged weary uncanny mutating", "neutral")
    _faces("flintcop", "flint", 1.0, 130, "neutral smile surprised confused sad crying scared anxious determined angry blush uncanny",
           "smile", (("real", None), ("memory", SaturationMatrix(.6))))
    _faces("flintpris", "pris", 1.0, 130, "neutral sad crying surprised pained horrified scared anxious determined angry weary uncanny", "anxious")
    _faces("flintsoul", "soul", 1.0, 100, "neutral smile surprised confused sad crying scared anxious determined angry blush uncanny", "neutral")
    for _e in "neutral smile surprised confused sad pained horrified growl determined roar uncanny feral".split():
        renpy.image(("wolf", "real", _e), _spr("images/chara/expr/wolf_%s.webp" % _e, 1.24, 20))
    _faces("flintmon", "mon", 1.2, 20, "neutral smile surprised confused sad pained horrified growl determined roar uncanny feral", "neutral")
    renpy.image(("wolf", "real"), _spr("images/chara/expr/wolf_neutral.webp", 1.24, 20))
    for _e in "neutral smile surprised confused sad crying scared anxious determined angry blush uncanny".split():
        renpy.image(("tl", "human", _e), _spr("images/maze/spirit_human_%s.png" % _e, 1.0, 120))
    renpy.image(("tl", "human"), _spr("images/maze/spirit_human_neutral.png", 1.0, 120))

init python:
    def hub_picture(st, at):
        """Phòng tròn theo giai đoạn, với những cánh cửa đã mở vẫn để ngỏ."""
        d = Fixed(Transform("images/bg/hub%d.png" % hub_stage(), zoom=2.0), xysize=(1920, 1080))
        for i in store.opened:
            x, y, w, h = door_rect(i)
            d.add(Transform(door_img(i, "_open"), pos=(x * 2, y * 2)))
        return d, None
image hub_bg = DynamicDisplayable(hub_picture)

image wolf shadow = _spr("images/maze/ken_wolf_shadow.png", 2.0, 20)
image flintmon shadow = _spr("images/maze/flint_monster_shadow.png", 2.0, 30)
image flintmon shadow sad = _spr("images/maze/flint_monster_shadow_sad.png", 2.0, 30)
image sci = _spr("images/chara/scientist_silhouette.webp", 1.15, 30)
image sci maze = _spr("images/maze/scientist_silhouette.png", 1.15, 30)
image puppet = _spr("images/maze/puppet_smile.png", 1.12, 0)

## Tinh linh: sáng -> mờ -> nhiễu
image tl orb = ConditionSwitch("len(opened) < 6", "spirit_a", "True", "spirit_b")
image spirit_a = Transform("images/maze/spirit_orb_bright.png", zoom=1.35)
image spirit_b = Transform("images/maze/spirit_orb_dim.png", zoom=1.2)
image spirit_g = Transform("images/maze/spirit_orb_glitch.png", zoom=1.35)
image tl glitch:
    "spirit_g"
    pause .12
    "spirit_a"
    pause .07
    "spirit_g"
    xoffset 9
    pause .16
    "spirit_b"
    xoffset -6
    pause .1
    repeat

image black = Solid("#040406")
image white = Solid("#f3f1ec")
image sunmark = Transform("images/black_sun_logo.webp", zoom=.8)

## ---- Vị trí và chuyển động ----------------------------------------------------
transform mid:
    xalign .5 yalign 1.0
transform lft:
    xcenter .27 yalign 1.0
transform rgt:
    xcenter .73 yalign 1.0
transform orbpos(x=.7, y=.32):
    subpixel True
    xcenter x ycenter y alpha 0.0
    linear .4 alpha 1.0
    parallel:
        ease 2.1 yoffset -16
        ease 2.1 yoffset 12
        repeat
    parallel:
        ease 3.3 xoffset 14
        ease 3.3 xoffset -14
        repeat
transform fadeinup:
    on show:
        alpha 0.0 yoffset 24
        easeout .5 alpha 1.0 yoffset 0
transform jitter:
    xoffset 0
    pause .05
    xoffset 7
    pause .04
    xoffset -5
    pause .05
    repeat
transform slowzoom:
    subpixel True
    align (.5, .5) zoom 1.0
    linear 14 zoom 1.09
transform ashfade:
    subpixel True
    alpha 1.0 yoffset 0
    linear 5.0 alpha 0.0 yoffset -60
transform upside:
    xalign .5 yalign .5 yzoom -1.0

image ash = SnowBlossom(Solid("#efece6", xysize=(6, 6)), count=90, xspeed=(-30, 60), yspeed=(-90, -30), start=0, horizontal=False)
image ashfall = SnowBlossom(Solid("#dcd9d3", xysize=(4, 4)), count=70, xspeed=(-20, 20), yspeed=(30, 80), start=0)
image purplerain = SnowBlossom(Solid("#a45cff", xysize=(3, 42)), count=60, xspeed=(-4, 4), yspeed=(900, 1300), start=0)
image paperstorm = SnowBlossom(Solid("#efeae0", xysize=(26, 18)), count=60, xspeed=(300, 700), yspeed=(120, 400), start=0)

define slow = Dissolve(1.2)
define med = Dissolve(.5)
