## NHÓM A: NHỮNG CHIẾC MẶT NẠ

label door_1:
    call door_in(1, "door1_family_house", "memory") from _call_door_in
    show ken neutral at lft
    with med
    k smile "Là nhà! Tinh linh ơi, một cái nhà thật này!"
    "Có mùi gỗ cũ và mùi cơm nguội. Đèn vẫn sáng, như thể cả nhà chỉ vừa bước ra ngoài."
    hide ken
    with med
    $ seen = set()
    while len(seen) < 3:
        window hide
        hide ken
        with med
        call screen hotspots([("photo", 780, 230, 360, 236, "Bức ảnh gia đình trên tường"), ("report", 760, 786, 190, 80, "Tờ giấy đánh máy"), ("draw", 1000, 780, 210, 90, "Bức vẽ bằng bút sáp")], seen)
        $ spot = _return
        $ seen.add(spot)
        if spot == "photo":
            show ken confused at lft
            "Bố, mẹ, và một đứa trẻ. Khuôn mặt của cả ba đều bị cạo trắng, cạo sâu đến mức rách cả giấy."
            k confused "Ai nghịch dại thế này... Tinh linh, đứa bé này là tôi à?"
            tl "Cậu nghĩ sao?"
            k anxious "Tôi không biết. Nó không có mặt mà."
        elif spot == "report":
            show ken confused at lft
            "“BÁO CÁO NHIỆM VỤ — TUYỆT MẬT.” Phần giữa bị xé mất. Ở góc dưới là một chữ ký."
            k smile "K... E... N. Là tên tôi! Tôi viết chữ đẹp thế này cơ à?"
            show ken confused
            "Mực đã khô từ lâu. Nét chữ của một người lớn, gãy gọn và mệt mỏi."
        else:
            show ken smile at lft
            "Một ngôi nhà. Một ông mặt trời màu đỏ. Một người que đội chiếc mũ có ngôi sao."
            "Bên dưới có dòng chữ nguệch ngoạc: “LỚN LÊN CON SẼ LÀM CẢNH SÁT. KEN, 10 TUỔI.”"
            k confused "Bức này thì đúng là tôi vẽ rồi. Nhưng... giấy ngả vàng hết cả."
    show ken neutral at mid
    with med
    show ken confused
    "Tờ báo cáo và bức vẽ nằm cạnh nhau trên bàn. Cùng một cái tên. Trong khung ảnh, chỗ của đứa trẻ vẫn trống."
    think "Khuôn mặt nào thuộc về chỗ trống đó?"
    menu (screen="mask_choice"):
        "Mặt tôi chứ mặt ai! Tôi mười tuổi, và đây là nhà tôi." (mask="child"):
            $ wear("child")
            show ken surprised
            "Cậu ướm mặt mình vào lớp kính. Vừa khít. Rồi khuôn mặt trong ảnh chớp mắt, còn cậu thì không."
        "Người ký báo cáo. Chữ ký và bức vẽ có cùng nét móc ở chữ N." (mask="cop"):
            $ wear("cop")
            show ken determined at mid
            tl "Ken... cậu vừa đối chiếu nét chữ à?"
            show ken neutral at mid
            k surprised "Hả? Tôi chỉ thấy chúng giống nhau thôi mà."
        "Không ai cả. Cạo sạch đi cho đỡ đau." (mask="beast"):
            $ wear("beast")
            $ fx("shake", "slash")
            show ken wild
            "Móng tay cậu đã cào lên tấm ảnh trước khi cậu kịp nghĩ. Những vết xước mới nằm trùng khít lên những vết xước cũ."
            k scared "...Là tôi cạo à?"
    "Tờ báo cáo rách ra một mảnh, rơi vào lòng bàn tay cậu."
    call pick(1) from _call_pick
    call mem_in("police_office", "memory") from _call_mem_in
    show flintcop memory smile at mid
    with med
    "Một chàng trai trẻ cười rạng rỡ dưới nắng, tay cầm hai ly cà phê."
    "Chàng trai tóc rối" "Anh Ken, nghỉ giải lao chút đi!"
    "Ken bé nhỏ nghiêng đầu nhìn từ góc phòng."
    think "Anh ấy có giọng giống Tinh linh thế nhỉ? Nhưng anh ấy cao hơn nhiều..."
    call mem_out("door1_family_house", "maze", "confused") from _call_mem_out
    tl "Ken? Cậu lại thấy gì à?"
    k smile "Một anh tóc rối. Anh ấy cho tôi cà phê, mà trẻ con đâu có được uống cà phê."
    return

label door_2:
    call door_in(2, "door2_classroom") from _call_door_in_1
    show ken neutral at lft
    show tl orb at orbpos(.8, .3)
    with med
    "Một lớp học. Bàn ghế làm toàn bằng sắt rỉ. Không có tiếng chuông, không có tiếng bạn bè."
    "Ken ngồi xuống bàn đầu. Tay cậu bé xíu trên mặt bàn. Nhưng cái bóng cậu hắt lên bảng thì cao gần ba mét."
    show ken scared at lft
    k scared "Tinh linh ơi... cái bóng đó không ngồi xuống cùng tôi."
    "Viên phấn tự nhấc mình lên."
    voice_q "ĐIỂM DANH. EM KEN."
    k scared "C... có ạ."
    voice_q "TRẢ LỜI CÂU HỎI: THỨ GÌ CÀNG GIỮ CHẶT CÀNG GÂY ĐAU ĐỚN?"
    $ tries = 0
label door_2_q:
    menu:
        "“Mảnh kính vỡ ạ?”":
            voice_q "SAI. MẢNH KÍNH CHỈ LÀM ĐAU BÀN TAY."
        "“Bàn tay của ai đó ạ?”":
            voice_q "GẦN ĐÚNG. EM ĐÃ TỪNG GIỮ MỘT BÀN TAY. EM ĐÃ BUÔNG."
        "“Sự thật ạ.”":
            jump door_2_ok
    $ tries += 1
    $ fx("shake", "growl")
    if tries == 1:
        show ken scared
        "Cái bóng trên bảng quay đầu lại nhìn cậu."
        tl "Đừng nghĩ bằng đầu, Ken. Thứ mà cậu vẫn đang tìm ấy. Mỗi lần nhặt được một mảnh của nó, cậu thấy thế nào?"
    else:
        show ken scared
        "Cái bóng nhích xuống một dãy bàn. Mùi lông ướt."
    jump door_2_q
label door_2_ok:
    voice_q "ĐÚNG. MỜI EM LÊN BẢNG NHẬN PHẦN THƯỞNG."
    show ken anxious
    "Ken bước lên. Cái bóng cũng bước tới, từ phía bên kia tấm bảng, cho đến khi hai bàn tay chạm nhau. Một nhỏ, một lớn."
    menu (screen="mask_choice"):
        "Bạn cũng bị bắt ở lại sau giờ học à? Mình về chung nhé." (mask="child"):
            $ wear("child")
            show ken smile
            "Cái bóng cúi đầu. Nó để cậu nắm lấy một ngón tay."
        "Mười cộng mười ba bằng hai mươi ba. Đó là số tuổi." (mask="cop"):
            $ wear("cop")
            show ken determined at lft
            "Dòng tính trên bảng tự gạch chân. Mười. Mười ba. Hai mươi ba."
            tl "Cậu... giải ra rồi sao?"
            show ken neutral at lft
            k smile "Phép cộng dễ ợt mà. Nhưng tuổi của ai?"
        "Tránh ra. Chỗ này là của tao." (mask="beast"):
            $ wear("beast")
            show ken wild at lft
            "Cái bóng nhe răng. Ken nhe răng. Không ai biết ai bắt chước ai."
    "Trong ngăn bàn có một vật tròn tròn, lạnh ngắt."
    call pick(2) from _call_pick_1
    call mem_in("hideout", "lab") from _call_mem_in_1
    "Bóng tối. Một chiếc xe lắc lư. Mùi thuốc mê ngọt lợ trong cổ họng."
    show kentort at mid
    with med
    show kentort weary
    "Chú cảnh sát bị trùm kín đầu. Chú ấy đang đếm nhẩm những khúc cua: trái, phải, phải, trái... Rồi mũi kim thứ hai cắm xuống, và mọi hướng đều tan ra."
    call mem_out("door2_classroom", "maze", "sad") from _call_mem_out_1
    k sad "Cái kim này cứ quay mãi. Tội nghiệp, nó không biết nhà ở đâu."
    return

label door_3:
    call door_in(3, "door3_mirror_room") from _call_door_in_2
    show ken neutral at lft
    with med
    "Một hành lang hẹp. Ở cuối chỉ có một tấm gương lớn đã nứt."
    k smile "Tôi phải soi gương à? Dễ mà."
    show mirrorcop gray smile at Transform(xcenter=.5, yalign=.5, zoom=.52, yoffset=-60)
    with slow
    show ken surprised
    "Người trong gương không phải là cậu."
    "Đó là một người đàn ông hai mươi ba tuổi mặc cảnh phục. Chú ấy đang mỉm cười."
    k smile "Chú cảnh sát! Cháu chào chú!"
    show ken confused
    "Môi người trong gương mấp máy cùng lúc với môi Ken. Chú ấy chờ. Như thể đến lượt cậu làm mẫu một khuôn mặt."
    menu:
        "Mỉm cười lại":
            show ken smile at lft
            show mirrorcop gray sad
            "Ken kéo hai khóe miệng lên. Người trong gương nhìn nụ cười đó, và nụ cười của chính chú ấy tắt dần."
            k anxious "Cháu cười sai ạ?"
        "Làm mặt nghiêm như chú ấy":
            show ken determined at lft
            show mirrorcop gray determined
            "Cậu hạ mi mắt, mím môi. Trong một nhịp thở, hai khuôn mặt giống nhau đến từng nếp nhăn."
            "Người trong gương giơ tay chào. Tay Ken đã giơ lên từ trước đó."
        "Khóc":
            show ken crying at lft
            show mirrorcop gray sad
            "Ken không định khóc. Nhưng khi nước mắt chảy ra, người trong gương thở phào, như thể đó mới là câu trả lời đúng."
    show ken anxious
    show mirrorcop gray sad
    "Ken áp bàn tay lên mặt kính. Người đàn ông lắc đầu."
    show purplerain
    with med
    play sound "audio/drip.wav"
    show ken sad
    show mirrorcop gray pained
    "Rồi chú ấy khóc. Nước mắt của chú ấy màu tím."
    "Người trong gương" "Đừng nhìn xuống tay cháu."
    menu (screen="mask_choice"):
        "Dạ. Cháu nhắm mắt lại rồi. Chú đừng khóc nữa nhé." (mask="child"):
            $ wear("child")
            show ken sad
            show mirrorcop gray sad
            "Có thứ gì đó chạm vào mu bàn tay cậu qua lớp kính. Lạnh, và dịu dàng."
        "Anh đang giấu tôi chuyện gì? Bao nhiêu người đã chết?" (mask="cop"):
            $ wear("cop")
            show ken determined
            show mirrorcop gray shocked
            "Người trong gương" "...Tất cả."
            "Ken không biết vì sao mình hỏi câu đó. Cậu càng không biết vì sao mình gật đầu."
        "Tao nhìn rồi. Tao thích đôi tay này." (mask="beast"):
            $ wear("beast")
            show ken wild
            show mirrorcop gray feral
            "Trong gương, phía sau người cảnh sát, một đôi mắt vàng mở ra."
    hide purplerain
    hide mirrorcop
    $ fx("shake", "glass")
    show ken surprised
    "Mặt kính vỡ tung. Khi tiếng leng keng lắng xuống, chỉ còn một mảnh nằm dưới chân cậu."
    call pick(3) from _call_pick_2
    call mem_in("lab_cell", "lab") from _call_mem_in_2
    show kentort at mid
    with med
    show kentort sad
    "Chú cảnh sát bị xích trong một căn phòng kính. Chú ấy đang nhìn hình phản chiếu của mình."
    show kentort shocked
    "Dưới lớp băng gạc trên cánh tay, có thứ gì đó đang mọc ra. Xám. Cứng. Từng sợi một."
    show kentort pained
    "Chú ấy không hét. Chú ấy chỉ quay mặt vào tường, để người ở phòng bên không nhìn thấy."
    call mem_out("door3_mirror_room", "maze", "sad") from _call_mem_out_2
    k confused "Tinh linh ơi... chú ấy trốn ai thế?"
    tl "Trốn một người mà chú ấy không muốn làm cho sợ."
    return

label door_4:
    call door_in(4, "door4_diner", "maze") from _call_door_in_3
    stop music fadeout 2.0
    show ken neutral at lft
    show flintcop memory at rgt
    with med
    "Một quán ăn nhỏ, ám khói. Mưa đập vào cửa kính mà không phát ra tiếng nào."
    "Một chàng trai tóc rối ngồi đối diện Ken, đẩy bát súp về phía cậu. Môi anh ấy cử động liên tục."
    "Không có âm thanh. Không có gì cả."
    k confused "Anh ơi, anh nói to lên được không? Em không nghe thấy!"
    show ken surprised
    "Những dòng chữ bắt đầu nhảy loạn xạ trên không trung."
label door_4_sub:
    window hide
    call screen subtitles([("a", "Món súp ngon lắm"), ("b", "Đừng tin hắn"), ("c", "Cứu em với, anh Ken"), ("d", "Hôm nay trời đẹp nhỉ"), ("e", "Em ổn mà")])
    if _return == "a":
        show flintcop memory anxious
        "Dòng chữ tan ra thành hơi nước. Chàng trai vẫn cười, nhưng tay anh ấy đang bấu vào mép bàn."
        jump door_4_sub
    elif _return == "b":
        show flintcop memory scared
        "Dòng chữ quay ngược lại, chỉ vào Ken."
        k scared "Hắn... là em á?"
        jump door_4_sub
    elif _return in ("d", "e"):
        $ fx("shake", "glitch")
        show flintcop memory uncanny
        "Chữ nhòe đi. Đó là một câu nói dối, loại người ta nói để người khác khỏi lo."
        tl "Tìm câu mà anh ấy không dám nói to ấy, Ken."
        jump door_4_sub
    play sound "audio/glitch.wav"
    show ken anxious
    show flintcop memory uncanny
    "Cả quán ăn khựng lại. Nụ cười của chàng trai vẫn ở đó, chỉ có đôi mắt là thay đổi."
    show ken scared
    show flintcop memory crying
    "Chàng trai tóc rối" "Cứu em với, anh Ken."
    "Đó là câu duy nhất có tiếng. Rồi mọi thứ lại câm lặng."
    menu (screen="mask_choice"):
        "Anh ăn súp của em đi. Ăn xong sẽ hết sợ." (mask="child"):
            $ wear("child")
            show ken smile
            show flintcop memory crying
            "Ken đẩy bát súp ngược lại. Chàng trai nhìn nó rất lâu. Một giọt nước rơi vào bát, từ bên trong mắt anh ấy."
        "Cậu đang ở đâu? Có mấy tên canh gác? Gõ xuống bàn cho tôi." (mask="cop"):
            $ wear("cop")
            show ken determined at lft
            play sound "audio/drip.wav"
            show ken determined
            show flintcop memory anxious
            "Ngón tay chàng trai gõ xuống. Một nhịp. Ngừng. Hai nhịp."
            think "Phòng 012. Ngay bên cạnh."
            show ken neutral at lft
            k surprised "Ơ... sao tôi hiểu được nhỉ?"
        "Kẻ nào làm mày khóc? Tao sẽ cắn nát cổ nó." (mask="beast"):
            $ wear("beast")
            show ken wild
            show flintcop memory scared
            "Chàng trai lắc đầu quầy quậy. Môi anh ấy ghép thành ba chữ: “Đừng thành thế.”"
    hide flintcop
    with slow
    show ken sad
    "Chiếc ghế đối diện trống không. Trên bàn chỉ còn một chiếc thìa, gãy làm đôi."
    call pick(4) from _call_pick_3
    call mem_in("rain_street", "memory") from _call_mem_in_3
    show flintcop memory at rgt
    show kencop memory at lft
    with med
    fc anxious "Anh Ken, ăn nhiều vào. Anh làm việc quá sức rồi, cứ thế này thì làm sao bảo vệ được người khác?"
    kc neutral "Cậu mới là người cần ăn đấy, lính mới. Có thực mới vực được đạo, hiểu chưa?"
    show kencop memory smile
    show flintcop memory smile
    "Chú cảnh sát nhận lấy chiếc thìa, cười khổ. Lần đầu tiên Ken thấy chú ấy cười mà không buồn."
    call mem_out("door4_diner", "maze", "smile") from _call_mem_out_3
    k confused "Anh tóc rối tên là gì, Tinh linh có biết không?"
    show tl glitch at orbpos(.6, .35)
    show ken anxious
    tl "...Không. Tôi không biết."
    hide tl
    return
