## NHÓM C & D: SỰ SỤP ĐỔ CỦA NHÂN TÍNH — VÀ CÁI TÊN VAY MƯỢN

label door_9:
    call door_in(9, "door9_rust_feast") from _call_door_in_8
    show ken neutral at lft
    with med
    "Một bàn tiệc sang trọng dài vô tận. Đĩa sắt, dao nĩa nhọn hoắt. Trên đĩa là thịt sống và linh kiện máy móc chảy dầu đen."
    k anxious "Đói... tôi đói quá..."
    tl "Ken, đừng. Đó không phải là đồ ăn."
    hide ken
    $ eaten = []
    while len(eaten) < 3:
        window hide
        hide ken
        call screen feast(eaten)
        $ eaten.append(_return)
        play sound "audio/growl.wav"
        if len(eaten) == 1:
            show ken smile at mid
            "Cậu bốc ăn, ngây thơ như một đứa trẻ bốc bánh trong tiệc sinh nhật."
            "Răng cậu đáng lẽ phải gãy. Nhưng thứ gãy là miếng sắt."
        elif len(eaten) == 2:
            show ken uncanny at mid
            "Bàn tay với lấy chiếc đĩa thứ hai dài hơn bàn tay lúc nãy. Lông mọc lún phún trên mu bàn tay. Cậu không thấy đau."
            think "Ngọt như mật ong."
        else:
            show ken uncanny at mid
            $ fx("red", "growl")
            show ken wild
            "Dầu đen và máu chảy xuống cằm. Cậu cười, miệng vẫn nhai."
            hide ken
    show ken uncanny at lft
    show tl orb at orbpos(.75, .3)
    with med
    tl "Ken! Dừng lại! Cậu đang đánh mất chính mình đấy!"
    show ken wild
    "Từ cuối bàn, những khối xích sắt và bánh răng tự lắp vào nhau, đứng dậy. Chúng cũng đói."
    menu (screen="mask_choice"):
        "Đừng đánh nhau! Các bạn ăn cùng đi, còn nhiều lắm!" (mask="child"):
            $ wear("child")
            show ken smile at lft
            "Ken đẩy đĩa của mình về phía trước. Đám sắt vụn ngần ngừ, rồi ngồi xuống. Bữa tiệc tiếp tục trong im lặng, và cậu lùi dần ra khỏi bàn."
        "Đất ơi, dựng tường chắn! Lùi lại phía sau tôi!" (mask="cop"):
            $ wear("cop")
            show ken determined at lft
            $ fx("quake", "quake")
            show ken determined
            "Vài mảnh đá vụn trồi lên rồi bị nghiền nát. Đất không nghe lời cậu nữa. Nhưng cậu vẫn đứng chắn trước đốm sáng, hai tay dang rộng, cho đến khi chúng bỏ đi."
        "Xé xác chúng. Dùng móng vuốt. Dùng răng nanh." (mask="beast"):
            $ wear("beast")
            $ fx("red", "slash")
            show ken wild
            "Tiếng kim loại gãy vụn hòa cùng tiếng gầm, thành một bản nhạc rùng rợn. Vị rỉ sét ngọt lịm."
            tl "..."
    show ken neutral
    "Trên chiếc đĩa cuối cùng, không có thức ăn. Chỉ có một vật nhỏ bằng đồng."
    call pick(9) from _call_pick_8
    call mem_in("hideout", "dread") from _call_mem_in_8
    play sound "audio/gun.wav"
    show kencop memory at lft
    show flintcop memory at rgt
    with med
    show kencop memory determined
    show flintcop memory scared
    "Mưa. Không phải mưa nước. Những hạt kim loại sắc nhọn rơi không ngừng."
    kc angry "Flint, lùi lại! Tôi yểm trợ!"
    fc angry "Anh hết đạn rồi còn gì! Em không đi đâu hết!"
    show kencop memory shocked
    show flintcop memory scared
    "Chú cảnh sát bắn viên cuối cùng. Vỏ đạn rơi xuống sàn, kêu một tiếng rất nhỏ. Chú ấy bắn trượt."
    call mem_out("door9_rust_feast", "maze", "anxious") from _call_mem_out_8
    show ken scared at lft
    k crying "Tôi vẫn đói... nhưng tôi không muốn ăn sắt nữa... Tinh linh, tôi làm sao thế này?"
    tl "Vì cái mặt trời đen kia đang cố lấy đi trái tim của cậu. Đi nhanh lên, Ken. Trước khi cậu quên mất vị của bát súp đó."
    return

label door_10:
    call door_in(10, "door10_white_void", "maze") from _call_door_in_9
    stop music fadeout 1.5
    show ken neutral at mid
    with med
    show ken anxious
    "Trắng. Không tường, không trần, không có cả tiếng vọng."
    "Sau rất nhiều bóng tối, thứ ánh sáng này còn đáng sợ hơn."
    k anxious "Tinh linh?"
    "Tinh linh không vào theo được. Ken chỉ có một mình."
    play sound "audio/heart.wav"
    beast "Không. Không một mình."
    show ken scared at mid
    "Giọng nói trầm đục vọng ra từ bên trong lồng ngực cậu."
    beast "Tại sao ngươi lại nhốt ta trong hình hài một đứa trẻ? Ta mạnh hơn. Ta không biết sợ."
    menu:
        "“Ông là ai?”":
            beast "Là cái ngươi gọi đến khi mọi thứ khác đã bỏ ngươi đi."
        "“Ông ở trong đó có chật không?”":
            beast "...Chật."
            "Giọng nói ngập ngừng. Có vẻ chưa ai từng hỏi nó câu đó."
        "“Ra khỏi người tôi!”":
            beast "Ra ư? Ngươi đã tự tay mở cửa cho ta vào mà."
    "Bóng của Ken trên nền trắng đứng dậy."
    hide ken
    show ken neutral at lft
    show wolf shadow at rgt
    with slow
    play sound "audio/howl.wav"
    show ken scared
    beast "Ngươi có nhớ mũi kim không? Mũi kim cuối cùng ấy. Ai là người cầm nó?"
    k anxious "Mấy người áo đen."
    beast "Không."
    $ fx("red", "heart")
    show ken scared
    "Một chớp nhoáng: một bàn tay run rẩy, đầy máu, tự đâm xuống ngực mình."
    k crying "Tôi không muốn nhớ cái đó."
    beast "Vậy thì để ta nhớ hộ. Đưa trái tim ngươi đây. Đổi lại, ngươi sẽ không bao giờ phải sợ nữa."
    menu (screen="mask_choice"):
        "Tôi sợ thật mà. Nhưng mình sợ chung cũng được. Ông nắm tay tôi đi." (mask="child"):
            $ wear("child")
            show ken smile
            "Con quái vật nhìn bàn tay chìa ra. Rất chậm, nó đặt một móng vuốt vào đó, khẽ đến mức không để lại vết xước."
            beast "...Đứa trẻ ngu ngốc."
        "Tôi cần sức mạnh của ngươi. Nhưng mệnh lệnh là do tôi đưa ra." (mask="cop"):
            $ wear("cop")
            show ken determined at lft
            "Hai đôi mắt nhìn nhau thật lâu. Một nụ cười đầy răng nanh hiện ra."
            beast "Rõ... thưa sếp."
        "Lấy đi. Tao chưa bao giờ cần nó." (mask="beast"):
            $ wear("beast")
            show ken uncanny at lft
            $ fx("red", "howl")
            show ken uncanny
            "Có thứ gì đó rời khỏi ngực cậu. Cậu chờ một cơn đau. Không có gì đến cả."
    show ken neutral
    "Khi cái bóng nằm xuống lại dưới chân cậu, trên nền trắng còn một hòn đá có hình trái tim."
    call pick(10) from _call_pick_9
    call mem_in("lab_ruined", "lab") from _call_mem_in_9
    show kentort at mid
    with med
    show kentort weary
    "Chú cảnh sát nằm trên sàn. Dây xích vẫn quấn quanh người. Phía xa có tiếng la hét."
    kt fierce "Nếu là người... thì không phá nổi thứ này."
    kt mutating "Vậy thì thôi. Không làm người nữa."
    call mem_out("door10_white_void", "maze", "neutral") from _call_mem_out_9
    show ken determined
    "Ken đi về phía cửa. Lần này, cái bóng ngoan ngoãn bước theo từng bước."
    return

label door_11:
    call door_in(11, "door11_birdcage") from _call_door_in_10
    "Tiếng la hét ập vào Ken trước cả khi cửa mở hết. Hàng chục giọng nói, đàn ông, đàn bà, trẻ con, chồng lên nhau."
    "Đó là một chiếc lồng chim khổng lồ. Trong bóng tối phía sau những song sắt là rất nhiều đôi mắt."
    show ken neutral at mid
    with med
    show ken anxious
    "Ken bước vào."
    stop music fadeout .1
    "Tất cả im bặt."
    k smile "Đừng sợ! Tôi đến... tôi đến để cứu mọi người!"
    show ken confused
    "Họ đều quay lại nhìn cậu. Không phải với ánh mắt cầu cứu."
    play sound "audio/heart.wav"
    show ken scared
    "Ken nhìn xuống nền nhà bóng loáng. Cái bóng trong vũng máu có hàm răng nhô ra khỏi môi."
    "Giọng ai đó" "Đừng ăn thịt chúng tôi."
    show ken scared at mid
    k crying "Không... không phải. Tôi là Ken mà. Tôi là người tốt mà."
    menu (screen="mask_choice"):
        "Tôi ngồi xuống đây nhé. Tôi quay mặt đi nhé. Mọi người chạy đi." (mask="child"):
            $ wear("child")
            show ken sad
            "Con quái vật bé nhỏ ngồi bó gối, úp mặt vào tường, hai tay bịt mắt. Phía sau cậu, từng bước chân rón rén đi ra."
            "Bước chân cuối cùng dừng lại một chút. Rồi cũng đi."
        "Từng người một, đi sát tường. Trẻ em ra trước. Đừng nhìn tôi." (mask="cop"):
            $ wear("cop")
            show ken determined at mid
            "Cậu bẻ cong hai song sắt rồi lùi lại. Họ làm theo. Không ai cảm ơn."
            "Cậu đếm. Mười chín, hai mươi... Cậu biết con số đáng lẽ phải là hai mươi sáu."
        "Sợ đi. Các người nên sợ." (mask="beast"):
            $ wear("beast")
            show ken uncanny at mid
            $ fx("quake", "growl")
            show ken wild
            "Tiếng gầm làm chiếc lồng rung lên. Lông vũ rơi như tuyết. Khi cậu nhìn lại, trong lồng không còn ai, và cậu không nhớ họ đi bằng cách nào."
    show ken sad
    "Một chiếc lông vũ đậu xuống tay cậu. Đầu lông dính máu còn ấm."
    call pick(11) from _call_pick_10
    call mem_in("lab_cell", "lab") from _call_mem_in_10
    show sci at lft
    show kentort at rgt
    with med
    show kentort sad
    "Chú cảnh sát bị xích cổ vào tường. Bên kia tấm kính, những người dân bị bắt đang bị ép nuốt thứ thuốc khiến họ phát điên."
    show kentort growl
    bs "Ngươi có thấy không, anh cảnh sát? Công lý của ngươi không thể lấp đầy bụng những người này."
    show kentort enraged
    bs "Ngươi muốn cứu người? Để xem khi ngươi không còn là người, ngươi cứu ai?"
    call mem_out("door11_birdcage", "maze", "sad") from _call_mem_out_10
    show ken scared at mid
    k crying "Họ sợ tôi, Tinh linh ạ."
    show ken sad
    tl "Tôi thì không."
    return

label door_12:
    call door_in(12, "door12_mist_room") from _call_door_in_11
    show ken neutral at lft
    with med
    show ken anxious
    "Căn phòng ngập sương mù. Hơi nước lạnh đọng thành giọt trên lông mi Ken."
    show ken scared
    "Tiếng cào. Rít lên từng hồi, từ phía bên kia."
    show flintmon shadow at rgt
    with slow
    play sound "audio/growl.wav"
    "Một con quái vật khác đang điên cuồng cào cấu bức tường. Nó cao gần bằng cái bóng của Ken. Nó quay lại."
    k surprised "Nó giống tôi quá."
    show ken angry
    think "Nó muốn giết mình. Phải giết nó trước."
    tl "Ken..."
    "Tinh linh chỉ gọi tên cậu. Nó không bảo cậu dừng, cũng không bảo cậu đánh."
    $ fx("red", "growl")
    hide ken
    $ marks = []
    $ clawhint = "Nhấn để vung móng vuốt"
label door_12_loop:
    window hide
    call screen clawing(marks, clawhint)
    if _return == "stop":
        jump door_12_stop
    $ marks.append(_return)
    $ fx("shake", "slash")
    if len(marks) == 1:
        $ clawhint = "Nó không đánh trả"
    elif len(marks) == 2:
        $ clawhint = "Có tiếng thì thầm"
        tl_bad "Không sao đâu..."
    elif len(marks) == 4:
        $ clawhint = "Tiếng thì thầm quen lắm"
        tl_bad "Không sao đâu... anh Ken..."
    elif len(marks) == 6:
        tl_bad "Sắp... xong rồi..."
    elif len(marks) >= 8:
        "Con quái vật khuỵu xuống. Nó vẫn chưa một lần giơ tay lên."
        jump door_12_fall
    jump door_12_loop
label door_12_stop:
    show ken scared at lft
    show flintmon shadow sad
    "Ken dừng lại. Móng vuốt của cậu run lên giữa không trung."
    "Con quái vật bước tới. Nó cầm lấy bàn tay đó, và tự ấn vào ngực mình."
label door_12_fall:
    show ken scared at lft
    show flintmon shadow sad
    with med
    show ken sad
    "Đôi mắt nó màu xanh. Rất buồn, và rất trong."
    menu (screen="mask_choice"):
        "Sao bạn không đánh lại? Bạn cũng đau mà!" (mask="child"):
            $ wear("child")
            show ken crying
            "Con quái vật nghiêng đầu. Nó giơ một ngón tay, quệt giọt nước trên má Ken. Giọt nước ngoan ngoãn bay lên, xoay tròn."
        "Tôi biết cậu. Tôi biết cậu mà. Nói tên cho tôi." (mask="cop"):
            $ wear("cop")
            show ken sad
            "Họng nó khò khè. Chỉ một âm bật ra được, vừa giống tiếng gầm, vừa giống một chữ F."
        "Đứng dậy! Đánh đi! Đừng nhìn tao như thế!" (mask="beast"):
            $ wear("beast")
            $ fx("shake", "growl")
            show ken scared
            "Nó chỉ nhìn. Trong đôi mắt ấy không có con quái vật nào. Chỉ có hình bóng của Ken."
    hide flintmon
    with slow
    show ken sad
    "Sương mù khép lại. Nó biến mất, để lại trong tay Ken một mảnh kim loại vừa bị giật khỏi ngực ai."
    call pick(12) from _call_pick_11
    call mem_in("police_office", "memory") from _call_mem_in_11
    show kencop memory at lft
    show flintcop memory at rgt
    with med
    show kencop memory neutral
    show flintcop memory anxious
    "Buổi sáng đầu tiên. Chú cảnh sát tự tay cài phù hiệu lên ngực một cậu lính mới. Cậu ta đứng thẳng đến mức run cả người."
    kc smile "Đừng làm mất đấy."
    fc determined "Em sẽ không bao giờ để ai lấy nó khỏi người em đâu, thưa sếp!"
    call mem_out("door12_mist_room", "maze", "anxious") from _call_mem_out_11
    show ken scared at mid
    k sad "Tinh linh. Con quái vật đó có đau không?"
    show tl glitch at orbpos(.7, .32)
    show ken crying
    tl "...Hết đau rồi."
    hide tl
    return

label door_13:
    call door_in(13, "door13_final_chair") from _call_door_in_12
    stop music fadeout 3.0
    "Không có quái vật."
    "Chỉ có một chiếc ghế gỗ, và một ống thuốc rỗng lăn trên sàn. Trên tường, chữ viết bằng máu còn tươi."
    show ken neutral at lft
    show tl orb at orbpos(.76, .3)
    with med
    show ken confused
    "“Nếu tất cả ký ức đều là giả dối, và hình hài này là của dã thú... Vậy ai là người đã cho ngươi cái tên Ken?”"
    show ken neutral
    "Ken ngồi xuống ghế. Con quái vật ba mét thu mình lại, hai tay đặt trên đầu gối, như trong giờ học."
    $ tries = 0
label door_13_ask:
    window hide
    $ answer = renpy.input("Ai đã cho cậu cái tên Ken?", length=24).strip().lower()
    if "flint" in answer:
        jump door_13_ok
    $ tries += 1
    if "tinh linh" in answer or "tinhlinh" in answer or "đốm" in answer:
        show ken surprised
        "Ken quay sang đốm sáng."
        k surprised "Là bạn. Lúc tôi tỉnh dậy, bạn đã gọi tôi là Ken. Trước cả khi tôi biết mình là ai."
        tl "Ừ. Nhưng tôi cũng có một cái tên mà, Ken. Cậu đã nghe thấy nó rồi. Trong nhà hát."
    elif answer in ("ken", "tôi", "toi", "mình", "minh"):
        show ken anxious
        "Vệt máu trên tường chảy thêm một chút."
        tl "Không ai tự gọi tên mình trong bóng tối được cả. Phải có một người khác gọi."
    elif answer == "":
        "Căn phòng chờ. Nó có thể chờ mãi mãi."
    else:
        show ken sad
        "Cái tên rơi xuống sàn, không có tiếng vọng."
        tl "Hãy nhớ tới người đã nói câu này: “Ken... tỉnh lại đi, Ken.”"
    if tries >= 3:
        "Trong túi Ken có thứ gì đó cọ vào nhau. Chiếc phù hiệu dính máu. Lần này, cậu đọc được."
        show ken scared
        think "F... L... I... N... T."
        menu:
            "“Flint.”":
                jump door_13_ok
    jump door_13_ask
label door_13_ok:
    play sound "audio/heart.wav"
    k sad "Flint."
    "Đốm sáng ngừng rung. Rất lâu, nó không nói gì."
    $ spirit_name = "Flint"
    hide tl
    show tl human at rgt
    with slow
    play music "audio/memory.wav" fadein 2.0
    tl smile "Anh nhớ rồi."
    k crying "Tinh linh... là anh tóc rối. Anh tóc rối là con quái vật trong sương mù."
    tl sad "Em xin lỗi vì đã nói dối là em không có tên. Em sợ anh nhớ ra em, rồi anh sẽ nhớ ra hết những chuyện còn lại."
    tl smile "Nhưng anh đi đến tận đây rồi. Anh lúc nào cũng thế, chẳng bao giờ chịu dừng."
    "Flint đưa tay về phía trước. Trong lòng bàn tay cậu ấy có một thứ gì đó đang tỏa sáng."
    tl neutral "Đây là món cuối cùng. Anh cầm lấy đi. Nó ấm lắm."
    menu (screen="mask_choice"):
        "Nếu tôi cầm nó... anh có biến mất không?" (mask="child"):
            $ wear("child")
            show ken crying
            tl sad "Có. Nhưng không phải tại em đâu, nhóc. Không phải tại em."
        "Tôi ra lệnh cho cậu ở lại. Nghe rõ chưa, lính mới?" (mask="cop"):
            $ wear("cop")
            show ken determined
            tl blush "Đây sẽ là lần đầu tiên em cãi lệnh anh. Phạt em chạy mười vòng nhé."
        "Không cầm. Không cầm. Không cầm." (mask="beast"):
            $ wear("beast")
            show ken angry
            show tl human smile
            "Con quái vật giấu cả hai tay ra sau lưng. Flint bật cười, rồi nhẹ nhàng kéo chúng ra."
    call pick(13) from _call_pick_12
    return
