################################################################################
## THE ENDLESS LABYRINTH — MÊ CUNG VÔ TẬN
## Luồng chính: mở đầu -> phòng tròn 13 cửa -> 13 mảnh gương -> sự thật -> kết
################################################################################

label start:
    if not persistent.warned:
        call content_warning from _call_content_warning
    jump prologue

label content_warning:
    scene black
    blackt "Trò chơi có cảnh bạo lực, tra tấn, thí nghiệm trên cơ thể người, mất mát và ánh sáng chớp.\n\nNó dành cho người từ 18 tuổi."
    blackt "Bạn có thể bật “Giảm chớp / rung” trong phần Tùy chỉnh bất cứ lúc nào."
    $ persistent.warned = True
    return

## ---- Vào / ra một mảnh ký ức thực tại ------------------------------------------
label mem_in(bgname, music="memory"):
    window hide
    $ hud_on = False
    $ fx("white", "flash")
    scene expression "bg " + bgname
    $ renpy.music.play("audio/%s.wav" % music, fadein=.8, fadeout=.4)
    with med
    return

label mem_out(bgname, music="dread", face="neutral"):
    window hide
    $ fx("white", "flash")
    scene expression "bg " + bgname
    $ renpy.show("ken " + face, at_list=[lft])
    $ renpy.music.play("audio/%s.wav" % music, fadein=1.0, fadeout=.6)
    $ hud_on = True
    with med
    return

label door_in(n, bgname, music="dread"):
    play sound "audio/door.wav"
    call card("CỬA %d" % n, DOORS[n][0]) from _call_card
    scene expression "bg " + bgname
    $ renpy.music.play("audio/%s.wav" % music, fadein=1.2, fadeout=.8)
    $ hud_on = True
    with slow
    return

## ---- Phòng tròn -----------------------------------------------------------------
label hub:
    $ ken_form = ken_stage()
    scene hub_bg
    play music "audio/maze.wav" fadeout 1.0 fadein 1.0 if_changed
    $ hud_on = True
    with slow
    call hub_talk from _call_hub_talk
    if len(opened) in (3, 6, 9, 12):
        call interlude from _call_interlude
        scene hub_bg
        play music "audio/maze.wav" fadein 1.0 if_changed
        $ hud_on = True
        with slow

label hub_pick:
    window hide
    scene hub_bg
    call screen hub_select
    $ n = _return
    play sound "audio/ui.wav"
    if n == 13 and len(opened) < 12:
        show tl orb at orbpos(.5, .4)
        tl "Cánh cửa đó bị xích. Không phải để nhốt cậu. Để chờ cậu."
        hide tl
        with med
        jump hub_pick
    call expression "door_%d" % n from _call_expression
    $ opened.append(n)
    if n == 13:
        jump mirrors
    jump hub

label hub_talk:
    $ n = len(opened)
    if n == 0:
        return
    show ken neutral at lft
    show tl orb at orbpos(.72, .32)
    with med
    if n == 1:
        k smile "Món đồ thứ nhất..."
        show ken confused
        "Cậu bé xòe bàn tay ra xem. Móng tay cậu đã dài hơn một chút, hơi nhọn và cứng như đá."
        k surprised "Ơ kìa, móng tay tôi bị sao thế này? Nhìn như móng mèo ấy!"
        show ken neutral
        "Ken đưa tay lên gặm theo thói quen của trẻ con. Đốm sáng nhìn cậu, không nói gì."
    elif n == 2:
        k anxious "Tinh linh, màu của bạn... nhạt đi rồi à?"
        tl "Tôi không sao. Chỉ cần cậu đi tiếp là được."
        k confused "Bạn nói chuyện giống mấy ông thầy đồ ở trường quá. Mà... trường học là gì nhỉ?"
    elif n == 3:
        show ken confused at lft
        "Áo phông của Ken đã rách. Cậu không nhớ nó rách lúc nào."
        k anxious "Tinh linh ơi, tôi thấy nóng quá. Giống như có ai đó đang nhóm lửa trong bụng tôi ấy."
        tl "Đừng để ngọn lửa đó nuốt chửng cậu. Hãy nhìn vào tôi này."
    elif n == 4:
        show ken anxious
        "Trên tường, những vệt gỉ sét chảy xuống. Có vệt không phải là gỉ sét."
        k confused "Đôi giày này chật quá. Lúc nãy nó vẫn vừa mà."
        tl "Đừng dừng lại, Ken. Nếu cậu dừng lại, cậu sẽ trở thành một phần của bóng tối này."
    elif n == 5:
        show ken determined at lft
        "Ken đứng quay lưng vào tường, mắt lướt qua từng lối ra. Một, hai, ba... mười ba. Cậu đếm như đã làm việc này cả ngàn lần."
        tl "Ken? Cậu vừa nhớ lại gì sao?"
        show ken neutral at lft
        k surprised "Hả? Không... Tôi chỉ thấy trong đầu có chú cảnh sát kia làm vậy, nên tôi làm theo thôi."
    elif n == 6:
        show ken scared at lft
        "Cậu định lau mồ hôi, rồi giật mình. Suýt nữa móng vuốt của chính cậu đã rạch vào mặt."
        k crying "Tay tôi... tay tôi gớm ghiếc quá! Tôi muốn bàn tay cũ cơ! Tôi muốn về nhà!"
        show ken sad
        tl "Nó không gớm ghiếc đâu. Đó là thứ để cậu bảo vệ những người cậu yêu thương."
    elif n == 7:
        show ken anxious
        "Ken khịt mũi. Cậu ngửi thấy mùi sợ hãi của chính mình, và mùi hơi nước nhạt nhòa tỏa ra từ đốm sáng."
        k smile "Tinh linh, nếu tôi lấy đủ mười ba món đồ, tôi sẽ trở lại làm người chứ? Tôi sẽ đi tìm anh tóc rối, cho anh ấy xem hết."
        show tl glitch at orbpos(.72, .32)
        show ken confused
        tl "Đúng vậy, Ken. Cậu phải... cố... —ố lên."
        "Ánh sáng xanh khẽ lóe lên như một tiếng nấc."
    elif n == 8:
        show ken uncanny at lft
        k uncanny "Mạnh quá... Tinh linh nhìn xem, tôi mạnh quá!"
        k wild "Tôi không cần đất nữa! Tôi có thể xé xác tất cả!"
        tl "Cậu đang trở thành thứ mà chúng muốn, Ken ạ..."
        show ken scared at lft
        k scared "...Tại sao tôi lại thấy vui khi phá hủy chúng?"
    elif n == 9:
        "Những bức tường đá đã không còn là đá. Chúng ấm. Chúng phập phồng."
        "Cái bóng của Ken phủ kín nửa căn phòng. Áo phông trắng chỉ còn là vài mảnh vải."
        k sad "Tinh... linh... Tại sao tôi càng mạnh, bạn lại càng mờ đi?"
        call confront from _call_confront
    elif n == 10:
        k wild "Đói."
        tl "Còn ba cánh cửa. Cố lên, Ken."
        k confused "Tên đó... là tên ai?"
        tl "Tên cậu. Tôi sẽ nhắc cho đến khi cậu nhớ."
    elif n == 11:
        show tl glitch at orbpos(.72, .32)
        "Đốm sáng chỉ còn bằng một hạt lân tinh. Mỗi lần nó nói, có tiếng rè như băng cassette hỏng."
        tl_bad "Anh K—... cậu... đừng bỏ lại tôi."
        k sad "Không... bỏ."
    elif n == 12:
        "Sợi xích trên cánh cửa cuối cùng rơi xuống. Không ai chạm vào nó."
        k determined "Mười hai."
        tl "Chỉ còn một thôi. Bên trong không có quái vật."
        k confused "Vậy có gì?"
        tl "Một câu hỏi."
    hide ken
    hide tl
    with med
    return

label confront:
    show ken determined
    "Con quái vật đứng thẳng dậy trên hai chân sau. Đốm sáng trước mặt nó bé như một hạt cát."
    k sad "Mỗi lần tôi lấy được đồ chơi, tôi lại thấy chú cảnh sát kia đau đớn. Tôi lại thấy anh tóc rối khóc. Bạn biết họ là ai, đúng không?"
    $ fx("quake", "quake")
    k angry "Trả lời tôi! Bạn nói bạn dẫn đường... nhưng bạn dẫn tôi đi đâu? Đến chỗ để tôi thành cái thứ này à?"
    menu (screen="mask_choice"):
        "Nếu tôi mở hết các cửa... tôi có còn là Ken không?" (mask="child"):
            $ wear("child")
            show ken sad
            tl "Dù hình hài cậu có ra sao, dù tay cậu có dính máu... linh hồn cậu vẫn là người anh mà tôi tôn trọng nhất."
            k surprised "Anh?"
            tl "...Tôi lỡ lời thôi."
        "Khai thật đi. Cậu là ai, và ai cử cậu đến?" (mask="cop"):
            $ wear("cop")
            show ken determined
            "Giọng nói trầm, gọn, không phải của một đứa trẻ. Đốm sáng như đứng nghiêm lại."
            tl "Tôi là người sẽ không bao giờ bỏ rơi cậu. Hết báo cáo."
            k confused "Hết... báo cáo. Ai hay nói câu đó nhỉ?"
        "Dối trá! Tại sao bạn khóc trong đầu tôi mỗi khi tôi xé xác quái vật?" (mask="beast"):
            $ wear("beast")
            $ fx("red", "growl")
            show ken wild
            "Móng vuốt vung lên, rồi dừng lại cách đốm sáng một sợi tóc."
            show ken sad
            tl "Vì mỗi lần như thế, tôi lại đau thay cho cậu."
    k angry "Tôi sẽ mở. Nhưng nghe cho kỹ đây. Nếu chú cảnh sát kia chết, hoặc nếu anh tóc rối biến mất... tôi sẽ san bằng cả cái mê cung này, và cả bạn nữa."
    return

## ---- Chương đệm: nhật ký máy --------------------------------------------------------
label interlude:
    window hide
    $ n = len(opened)
    $ hud_on = False
    stop music fadeout 1.0
    $ fx("pixel", "glitch")
    scene black
    play music "audio/lab.wav" fadein 1.0
    with med
    if n == 3:
        log "Nhật ký theo dõi — mẫu số 013"
        log "Mẫu số 013 đang phản ứng mạnh với huyết thanh."
        log "Nhịp tim: 148. Đối tượng đang chìm vào trạng thái ảo giác sâu."
        log "Ghi nhận: khóe miệng đối tượng nhếch lên.\nPhân loại: mỉm cười."
    elif n == 6:
        log "Nhật ký theo dõi — mẫu số 013"
        log "Biến đổi thể xác: 41%%. Xương đòn, cẳng tay, xương hàm: đang tái cấu trúc."
        log "Ma thuật hệ đất: bị huyết thanh lấn át."
        log "Yêu cầu bác sĩ trực xác nhận tăng liều.\n...\nKhông có phản hồi."
    elif n == 9:
        log "Nhật ký theo dõi — mẫu số 013"
        log "Biến đổi thể xác: 78%%. Vùng thùy trán vẫn giữ một liên kết cảm xúc cực kỳ bền vững."
        log "Nguồn liên kết: không xác định.\nThành phần: nước."
        log "Yêu cầu bác sĩ trực xác nhận.\n...\nKhông có phản hồi.\n...\nKhông có nhân sự trong phòng."
    else:
        log "Nhật ký theo dõi — mẫu số 013"
        log "Biến đổi thể xác: 99%%."
        log "Cảnh báo: phát hiện hai nguồn nhiệt trong phòng thí nghiệm."
        log "Nguồn nhiệt 1: Mẫu 013.\nNguồn nhiệt 2: Mẫu 012."
        play sound "audio/heart.wav"
        log "Khoảng cách giữa hai nguồn nhiệt:"
        log "0,0 mét."
    $ fx("pixel", "glitch")
    return
