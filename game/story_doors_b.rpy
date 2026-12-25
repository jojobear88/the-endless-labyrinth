## NHÓM B: SỰ SAI LỆCH CỦA THỰC TẠI

label door_5:
    call door_in(5, "door5_archive") from _call_door_in_4
    show ken neutral at lft
    with med
    "Tủ hồ sơ bằng kim loại chất cao tới trần. Bóng đèn duy nhất đung đưa dù không có gió."
    k confused "Tìm gì ở đây bây giờ? Tôi đọc còn chưa sõi."
    tl "Tìm con số mà họ gọi cậu."
    hide ken
    with med
    $ drs = []
label door_5_loop:
    window hide
    hide ken
    call screen cabinet(drs)
    $ num = _return
    play sound "audio/door.wav"
    if num == 13:
        jump door_5_found
    if num not in drs:
        $ drs.append(num)
    if len(drs) == 1:
        show ken confused at lft
        "Trong ngăn kéo chỉ có một tờ giấy, trên đó là một dòng chữ duy nhất:"
        think "“Ken đã chết từ 72 giờ trước. Kẻ đang đọc dòng này không phải là Ken.”"
        k confused "Kỳ cục. Tôi đang đọc đây mà."
    elif len(drs) == 2:
        show ken anxious at lft
        "Vẫn là dòng chữ đó. Vẫn nét chữ đó."
        think "“Ken đã chết từ 72 giờ trước. Kẻ đang đọc dòng này không phải là Ken.”"
    elif len(drs) == 3:
        show ken scared at lft
        "Lại nó. Lần này mực còn ướt."
        tl "Không phải ngăn đó. Con số của cậu bắt đầu bằng số không."
    else:
        show ken scared at lft
        "Dòng chữ y hệt. Ngăn kéo tự đóng sập lại."
    jump door_5_loop
label door_5_found:
    "Ngăn kéo số 013 nặng trịch. Bên trong có một tập hồ sơ dày. Trang nào cũng bị bôi đen."
    show ken determined at mid
    with med
    show ken determined
    "Tay cậu lật trang rất nhanh. Tên, ngày sinh, số hiệu: bôi đen. Người liên hệ khẩn cấp: bôi đen."
    "Chỉ còn trang cuối, một câu hỏi đánh máy: “ĐỐI TƯỢNG TỰ NHẬN MÌNH LÀ AI?” Bên dưới là một ô trống."
    menu (screen="mask_choice"):
        "Em là Ken. Em mười tuổi. Em thích vẽ." (mask="child"):
            $ wear("child")
            show ken smile
            "Chữ của cậu xiêu vẹo tràn ra ngoài ô. Tập hồ sơ khẽ ấm lên, như có người vừa thở phào."
        "Ken, 23 tuổi. Đội đặc nhiệm. Năm năm công tác." (mask="cop"):
            $ wear("cop")
            show ken determined
            "Cậu viết một mạch không ngừng. Xong rồi mới nhìn xuống, và không hiểu nổi dòng chữ mình vừa viết."
            tl "Ken... cậu nhớ ra rồi sao?"
            k surprised "Tôi không... Chú cảnh sát cầm tay tôi viết đấy."
        "013." (mask="beast"):
            $ wear("beast")
            show ken wild
            "Cậu không dùng bút. Ba con số rạch sâu xuống tận đáy ngăn kéo."
    "Dưới đáy tập hồ sơ có một vật kẹp lại, mỏng và lạnh."
    call pick(5) from _call_pick_4
    call mem_in("lab_cell", "lab") from _call_mem_in_4
    show sci at lft
    show kentort at rgt
    with med
    show kentort shocked
    bs "Trụ sở của ngươi vừa nhận được giấy báo tử. Cả hai người."
    show kentort enraged
    bs "Hồ sơ, ảnh thẻ, bảng lương. Ngày mai, sẽ không còn ai nhớ là phải đi tìm các ngươi."
    show kentort weary
    "Chiếc kính của ai đó rơi xuống sàn. Một gót giày giẫm lên."
    call mem_out("door5_archive", "maze", "sad") from _call_mem_out_4
    k sad "Tinh linh, nếu không còn ai nhớ mình... thì mình có còn không?"
    tl "Còn. Chỉ cần một người nhớ là đủ."
    return

label door_6:
    call door_in(6, "door6_chem_rain") from _call_door_in_5
    show purplerain
    show ken scared at lft
    show tl orb at orbpos(.75, .3)
    with med
    show ken scared
    "Hành lang ngập nước màu tím. Từ trần nhà, từng giọt hóa chất rơi xuống, xèo xèo."
    k scared "Cái nước đó... nó làm tôi đau. Tôi nhớ nó... nó đâm vào người tôi..."
    tl "Tôi ở đây. Đi sát vào t—"
    hide tl
    play sound "audio/glitch.wav"
    "Đốm sáng tắt."
    k anxious "Tinh linh?"
    "Không có tiếng trả lời. Chỉ có tiếng nước chảy ngược từ dưới đất lên."
    k crying "Tinh linh ơi, đừng đùa mà! Tinh linh!"
    show ken scared
    "Trong cơn hoảng loạn, Ken quỳ thụp xuống, áp tay vào nền đá. Cậu gọi đất, như một người lớn trong đầu cậu vẫn làm."
    $ fx("quake", "quake")
    "Đất nghe lời cậu. Nó trồi lên. Nhưng nó trồi lên thành hình những bàn tay người."
    window hide
    hide ken
    call screen grabbing
    play sound "audio/drip.wav"
    show ken neutral at lft
    with med
    show ken sad
    "Khi Ken thôi giãy giụa, những bàn tay cũng thôi siết. Chúng chỉ đang bám. Như người ta bám vào thứ cuối cùng còn nổi trên mặt nước."
    menu (screen="mask_choice"):
        "Các bạn cũng lạc đường ạ? Bám vào tôi đi, tôi kéo cho." (mask="child"):
            $ wear("child")
            show ken smile
            "Một bàn tay nhỏ hơn hẳn những bàn tay khác nắm lấy ngón út của cậu. Rồi tất cả chìm xuống, rất nhẹ."
        "Tôi xin lỗi. Tôi đã đến quá muộn." (mask="cop"):
            $ wear("cop")
            show ken sad at lft
            "Cậu không hiểu mình xin lỗi ai. Nhưng từng bàn tay một buông ra, như thể đã chờ câu đó từ rất lâu."
        "Buông ra. Kẻ yếu thì phải chìm." (mask="beast"):
            $ wear("beast")
            show ken wild at lft
            "Những bàn tay buông ra ngay. Không phải vì được giải thoát. Vì sợ."
    show tl orb at orbpos(.75, .3)
    with med
    show ken crying
    tl "—ôi. Đi sát vào tôi. Ken? Sao cậu khóc?"
    k crying "Bạn vừa biến mất! Lâu lắm!"
    tl "Tôi... xin lỗi. Ở bên kia, tôi bị ngắt mất một lúc."
    k confused "Bên kia nào?"
    "Tinh linh không trả lời. Trên mặt nước tím có một ống thủy tinh nổi lên, bên trong là một giọt nước trong veo, lấp lánh như kim cương."
    hide purplerain
    call pick(6) from _call_pick_5
    call mem_in("rooftop_night", "memory") from _call_mem_in_5
    show kencop memory at lft
    show flintcop memory at rgt
    with med
    "Sân thượng trụ sở cảnh sát, một đêm đầy sao. Anh tóc rối đang vụng về nặn những bong bóng nước nhỏ, cho chúng bay lơ lửng."
    fc smile "Anh Ken, sau này khi hết giặc, em sẽ dùng nước của mình để trồng một vườn hoa thật lớn. Lúc đó anh đến xem nhé?"
    kc determined "Lo mà tập luyện cho tốt đi, đồ ngốc. Hoa của cậu mà không đẹp là tôi phạt chạy mười vòng đấy."
    show kencop memory smile
    fc blush "Thế là anh hứa rồi nhé!"
    call mem_out("door6_chem_rain", "maze", "crying") from _call_mem_out_5
    show ken crying
    "Một giọt nước mắt của Ken rơi xuống ống nghiệm."
    k sad "Cái anh tóc rối này... anh ấy tốt bụng quá. Anh ấy muốn trồng hoa..."
    return

label door_7:
    call door_in(7, "door7_theater") from _call_door_in_6
    show ken neutral at lft
    with med
    "Cánh cửa bọc nhung đỏ, bốc mùi như chuột chết. Phía sau là một nhà hát cổ. Ghế khán giả trống không, phủ đầy bụi."
    k smile "Ồ, xem kịch sao?"
    show puppet at mid
    with slow
    show ken confused
    "Đèn rọi xuống sân khấu. Một bản nhạc méo mó nổi lên, lẫn trong tiếng rít của kim loại."
    show sci maze at Transform(xcenter=.76, yalign=1.0)
    with med
    show ken scared
    "Những kẻ mặc áo choàng đen trói một con rối lên bàn sắt, rồi thay nhau đâm những ống tiêm dài vào người nó. Sợi len đỏ chảy ra như máu."
    show ken scared at lft
    k crying "Dừng lại đi... đừng làm thế với chú ấy... chú ấy đau lắm..."
    show ken scared
    "Nhưng con rối đóng vai nạn nhân không hề giãy giụa."
    show puppet at mid, jitter
    "Nó đang cười."
    show ken uncanny
    "Ken đưa tay lên mặt mình. Khóe miệng cậu cũng đang cong lên. Cậu không hề bảo nó làm thế."
    show ken uncanny at lft
    k uncanny "Tôi... tôi không cười. Tinh linh, tôi không cười mà!"
    hide sci
    "Tất cả con rối đồng loạt xoay đầu về phía Ken."
    puppet "Trẻ con... không được xem kịch..."
    $ fx("red", "slash")
    show ken scared at lft
    "Dây thừng phóng ra từ những hốc mắt đen ngòm, quấn chặt lấy chân cậu, rồi tới cổ."
    menu (screen="mask_choice"):
        "Hạ màn đi! Vở này không vui! Cho chú ấy về nhà!" (mask="child"):
            $ wear("child")
            show ken angry
            "Tiếng hét của một đứa trẻ vang khắp nhà hát trống. Con rối nạn nhân chớp mắt. Nó giơ tay, tự kéo sợi dây màn."
            $ fx("shake", "chain")
            "Tấm nhung đỏ sập xuống, đè lên tất cả."
        "Sàn gỗ. Không đủ đất. Phải chạm tới nền móng bên dưới. Địa chấn... nổ!" (mask="cop"):
            $ wear("cop")
            show ken determined at lft
            $ fx("quake", "quake")
            show ken determined
            "Những cột đá đâm xuyên sàn nhà, nghiền con rối thành mảnh vụn. Ken đáp xuống với tư thế quỳ một gối, một tay chạm đất."
            tl "Đó là kỹ thuật điều khiển đất cấp cao. Cậu nhớ lại rồi sao?"
            show ken neutral at lft
            k surprised "Ơ... tôi vừa làm gì thế?"
        "Cắn." (mask="beast"):
            $ wear("beast")
            $ fx("red", "growl")
            show ken wild
            "Dây thừng đứt giữa hai hàm răng. Vị len và vị gỗ. Cậu không dừng lại ở sợi dây."
            show ken uncanny
            "Khi đèn sáng, sân khấu chỉ còn mùn cưa. Lưỡi cậu đầy dằm."
    hide puppet
    with med
    show ken sad
    "Giữa đống đổ nát là một chiếc mặt nạ cười đã vỡ đôi. Ken chạm vào nó, và chỉ thấy một nỗi buồn vô hạn."
    call pick(7) from _call_pick_6
    call mem_in("lab_cell", "lab") from _call_mem_in_6
    show flintpris at rgt
    show kentort at lft
    with med
    show flintpris crying
    show kentort shocked
    "Sau lớp kính dày, anh tóc rối bị xích. Mặt anh ấy đẫm mồ hôi và nước mắt."
    kt enraged "Thả cậu ấy ra! Lũ khốn, hãy lấy tôi làm thí nghiệm đây này! Đừng chạm vào Flint!"
    show flintpris uncanny
    "Chàng trai ngẩng lên. Thấy có người đang nhìn, anh ấy vội cong môi, đeo lên một nụ cười."
    show kentort sad
    fp uncanny "Em không sao đâu, anh Ken. Rồi mình sẽ về mà."
    call mem_out("door7_theater", "maze", "scared") from _call_mem_out_6
    show ken scared at mid
    k crying "Tên anh ấy là Flint. Tinh linh... tại sao mấy người áo đen lại xấu xa thế? Tại sao chú cảnh sát kia không cứu được bạn mình?"
    show ken sad
    "Đốm sáng khẽ chạm vào trán Ken, tỏa ra hơi ấm dịu nhẹ."
    show ken neutral
    tl "Chú ấy chưa thua đâu. Chú ấy vẫn đang chiến đấu... bên trong cậu."
    return

label door_8:
    call door_in(8, "door8_observation", "lab") from _call_door_in_7
    show ken neutral at lft
    with med
    "Một phòng điều khiển tối om. Sau tấm kính lớn, một thứ gì đó bị treo giữa những ống dẫn màu tím."
    k anxious "Nó đang co giật kìa. Nó bị ốm à?"
    bs "Ngươi muốn xem hắn biến thành thứ gì sao?"
    show ken scared
    "Không có ai trong phòng. Giọng nói phát ra từ chiếc micro trước mặt Ken. Đèn báo của nó chỉ sáng khi môi cậu cử động."
    k sad "Tôi muốn nó hết đau. Nút nào làm nó hết đau?"
    hide ken
    $ dose = 40
label door_8_loop:
    window hide
    hide ken
    call screen control_panel(dose)
    if _return == "break":
        jump door_8_break
    $ dose = min(200, dose + 30)
    $ fx("shake", "alarm")
    if _return == "up":
        show ken scared at lft
        "Con số nhảy lên. Thứ sau tấm kính oằn mình."
    elif _return == "down":
        show ken anxious at lft
        "Cậu bấm GIẢM. Con số vẫn nhảy lên."
        k surprised "Ơ? Tôi bấm giảm cơ mà!"
    else:
        show ken scared at lft
        "Cậu bấm NGẮT. Có tiếng cười khẽ trong loa. Con số vẫn nhảy lên."
    if dose >= 130:
        "Tất cả các nút đều chỉ làm một việc."
        think "Bàn điều khiển này không được làm ra để cứu ai cả."
    jump door_8_loop
label door_8_break:
    $ fx("white", "glass")
    show ken determined at lft
    with med
    "Tấm kính vỡ toang. Hơi lạnh tràn ra."
    show ken scared
    "Bây giờ không còn gì ngăn cách, Ken mới nhìn rõ. Thứ bị treo ở đó có một vết xước trên má. Cậu sờ lên má mình. Cùng một chỗ."
    menu (screen="mask_choice"):
        "Chú ơi, chú có lạnh không? Cho chú mượn áo cháu này." (mask="child"):
            $ wear("child")
            show ken sad at lft
            "Cậu khoác chiếc áo rách lên vai con quái vật. Chiếc áo bé tí. Đôi mắt vàng chớp một cái, rất chậm."
        "Đây là tôi. Tôi đang đứng ngoài nhìn chính mình." (mask="cop"):
            $ wear("cop")
            show ken confused
            "Vừa nói xong, cậu quên mất câu đó. Nhưng tấm kính vỡ thì nhớ: mảnh nào cũng phản chiếu cùng một khuôn mặt."
        "Dậy đi. Bẻ xích đi. Tao với mày cùng ra ngoài." (mask="beast"):
            $ wear("beast")
            show ken wild at lft
            "Đôi mắt vàng mở bừng. Trong lồng ngực Ken, có thứ gì đó trả lời."
    play sound "audio/chain.wav"
    "Một đoạn xích rơi xuống, gỉ sét, phủ đầy sương giá."
    call pick(8) from _call_pick_7
    call mem_in("lab_cell", "lab") from _call_mem_in_7
    show kentort at mid
    with med
    show kentort weary
    "Âm mười độ. Hơi thở của chú cảnh sát đóng băng trên râu."
    show kentort pained
    bs "Giữ lạnh cho đến khi cơn đột biến chững lại. Nếu tim hắn ngừng thì khởi động lại."
    "Chú ấy lẩm bẩm gì đó để giữ mình tỉnh táo. Ken ghé sát lại nghe."
    kt weary "Mười vòng... Hoa mà không đẹp... phạt chạy mười vòng..."
    call mem_out("door8_observation", "maze", "anxious") from _call_mem_out_7
    k anxious "Tinh linh, lạnh quá. Bạn đứng gần tôi thêm chút nữa được không?"
    return
