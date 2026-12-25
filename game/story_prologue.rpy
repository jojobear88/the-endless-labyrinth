## MỞ ĐẦU: CĂN PHÒNG TỐI VÀ ĐỐM SÁNG KHÔNG TÊN
label prologue:
    $ hud_on = False
    stop music fadeout 1.5
    call card("MỞ ĐẦU", "Căn phòng tối và\nđốm sáng không tên") from _call_card_1
    scene black
    with med
    blackt "Bóng tối không phải là sự vắng mặt của ánh sáng."
    blackt "Ở nơi này, bóng tối là một thực thể. Nó đặc quánh, nồng nặc mùi rỉ sắt và có vị chát đắng của tro bụi."
    play sound "audio/heart.wav"
    blackt "Cậu bé mở mắt."
    play music "audio/maze.wav" fadein 3.0
    scene bg starting_room
    with Dissolve(2.5)
    "Toàn thân cậu đau nhức như thể vừa bị một cỗ máy khổng lồ nghiền nát."
    "Cậu nằm co quắp trên nền đá lạnh. Không gian chật đến mức mỗi hơi thở ra đều chạm vào bức tường ẩm ướt ngay sát mũi."
    show ken neutral at mid
    with med
    show ken neutral
    "Cậu bé đưa tay lên quệt mũi theo bản năng, rồi khựng lại."
    show ken confused
    think "Mình là ai?"
    "Câu hỏi đó trống rỗng. Cậu nhìn đôi bàn tay mình, nhỏ bé, gầy gò, của một đứa trẻ mười tuổi."
    show ken crying at mid
    "Cậu muốn khóc, muốn gọi mẹ. Nhưng cậu không nhớ mặt mẹ mình như thế nào."
    "???" "Ken... tỉnh lại đi, Ken!"
    show ken neutral at lft
    show tl orb at orbpos(.7, .34)
    with med
    "Một giọng nói vang lên, trong trẻo và ấm áp như tiếng suối. Một đốm sáng nhỏ màu xanh nhạt bồng bềnh trước mặt cậu."
    k confused "Ken...? Đó là tên tôi sao?"
    tl "Đúng vậy. Đó là tên của cậu."
    menu:
        "“Được rồi. Nếu bạn nói vậy... thì tôi là Ken.”":
            show ken smile
            "Có một cái tên lúc này giống như tìm thấy một khúc gỗ mục giữa dòng nước lũ. Cậu ôm lấy nó ngay, hồn nhiên như mọi đứa trẻ."
        "“Tôi không thấy nó giống tên mình lắm...”":
            tl "Vậy cậu có cái tên nào khác không?"
            show ken sad
            "Cậu bé lục tìm. Bên trong chỉ có một cái hố không đáy."
            k anxious "...Không có. Thôi được. Tôi là Ken."
    $ ken_name = "Ken"
    k surprised "Vậy còn bạn? Bạn tên là gì? Bạn là kẹo bông biết bay à?"
    "Đốm sáng khựng lại, sắc xanh nhạt khẽ rung."
    tl "Tôi không có tên. Tôi chỉ là một tinh linh thôi. Tôi không phải kẹo, tôi sẽ dẫn đường cho cậu."
    $ spirit_name = "Tinh linh"
    k smile "Vậy tôi gọi bạn là Tinh linh nhé!"
    tl "Ừ. Nhưng tôi không thể giúp cậu chiến đấu hay mở khóa. Tôi chỉ có thể đi cùng. Mọi thứ còn lại, Ken phải tự mình vượt qua."
    show ken scared
    "Ken cười ngây ngô. Ngay sau đó, một cơn đau nhói chạy dọc sống lưng khiến cậu ngã khuỵu."
    call mem_in("police_office", "memory") from _call_mem_in_12
    show kencop memory at rgt
    with med
    "Một hình ảnh vụt qua như tia chớp. Một người đàn ông cao lớn mặc sắc phục cảnh sát, đứng trước gương chỉnh lại chiếc phù hiệu bạc."
    show kencop memory determined
    "Ánh mắt người đó sắc lạnh nhưng cương trực. Ken thấy mình như đang đứng ở góc phòng, nhìn sang."
    show kencop memory sad
    think "Đó là ai? Tại sao chú ấy lại có vẻ buồn thế?"
    call mem_out("starting_room", "maze", "scared") from _call_mem_out_12
    $ hud_on = False
    show ken determined at lft
    show tl orb at orbpos(.7, .34)
    with med
    tl "Ken? Cậu vừa nhớ lại gì sao?"
    "Cậu bé đã đứng thẳng dậy từ lúc nào. Tư thế cảnh giác, đôi mắt quét một vòng quanh phòng, không hề giống một đứa trẻ."
    show ken neutral at lft
    k smile "Hả? Không... tôi chỉ thấy một chú cảnh sát thôi. Mà chú ấy nhìn ngầu thật đấy!"
    "Trên đầu họ có một khe nứt. Ken bám lấy những gờ đá sắc nhọn, leo ra khỏi căn phòng chật chội."
    scene bg corridor
    show ken neutral at lft
    show tl orb at orbpos(.7, .3)
    with slow
    show ken anxious
    "Bên ngoài là một hành lang vô tận với những bức tường đá đen kịt. Hơi lạnh đè xuống nặng nề, như thể đang đứng dưới đáy đại dương."
    "Trên tường có một biểu tượng lạ: một vòng tròn với những tia sáng cụt lủn, tất cả đều đen như mực."
    k confused "Cái hình mặt trời này nhìn xấu quá, Tinh linh nhỉ? Nó trông như bị cháy sạm ấy."
    tl "...Ừ. Xấu lắm."
    "Hành lang dẫn tới một căn phòng tròn."
    play sound "audio/door.wav"
    scene bg hub1
    with slow
    show ken neutral at lft
    show tl orb at orbpos(.72, .3)
    with med
    k surprised "Oa! Nhiều cửa quá! Một, hai, ba... mười ba!"
    show ken confused
    "Cánh cửa nào cũng khắc cái mặt trời đen xì ấy. Ken bĩu môi."
    tl "Mỗi cánh cửa giữ một thứ thuộc về cậu. Cậu muốn mở cửa nào trước cũng được."
    k smile "Thật á? Cửa nào cũng được?"
    tl "Ừ. Thứ tự không thay đổi được những gì ở bên trong đâu."
    "Đốm sáng nói câu đó rất khẽ, như thể đã nói nó nhiều lần rồi."
    k neutral "Thế mở hết mười ba cửa thì sao?"
    show ken determined
    tl "Thì cậu sẽ biết Ken là ai."
    hide ken
    hide tl
    with med
    jump hub
