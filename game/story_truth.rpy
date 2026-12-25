## 13 MẢNH GƯƠNG — SỰ THẬT — KẾT
label mirrors:
    $ ken_form = "shadow"
    $ hud_on = False
    scene white
    with Dissolve(2.0)
    play music "audio/memory.wav" if_changed
    "Mười ba món đồ bay lên khỏi túi Ken. Chúng xoay thành một vòng tròn, và món nào cũng sáng như gương."
    "Trong mỗi mảnh gương là cùng một căn phòng, nhìn từ mười ba phía."
    $ seen = []
    $ truth_known = True
label mirrors_loop:
    window hide
    call screen shards(seen)
    $ n = _return
    $ seen.append(n)
    play sound "audio/glass.wav"
    $ shard_line = DOORS[n][3]
    think "[shard_line]"
    if len(seen) < 13:
        jump mirrors_loop
    play sound "audio/heart.wav"
    "Những mảnh gương khép lại thành một. Trong đó không có đứa trẻ nào cả."
    show ken neutral at lft
    show tl human at rgt
    with slow
    show ken sad
    tl sad "Anh Ken. Anh có muốn tỉnh lại không?"
    menu:
        "“Có.”":
            jump wake
        "“Không. Ở đây có anh. Tôi không muốn đi đâu hết.”":
            jump ending_loop

label ending_loop:
    show ken sad
    tl sad "..."
    tl smile "Em biết ngay là anh sẽ nói thế mà."
    hide tl
    with slow
    "Flint không giận. Cậu ấy chỉ mờ dần, rất chậm, cho đến khi nền trắng trống không."
    stop music fadeout 3.0
    scene black
    with Dissolve(2.5)
    blackt "Bóng tối không phải là sự vắng mặt của ánh sáng."
    blackt "Ở nơi này, bóng tối là một thực thể."
    play sound "audio/heart.wav"
    blackt "Cậu bé mở mắt."
    blackt "Không có ai gọi tên cậu."
    $ finish = "loop"
    jump finale

label wake:
    "Mảnh gương vỡ ra thành mười ba bậc thang trắng."
    tl neutral "Mỗi bậc thang là một chuyện có thật. Em sẽ đi cạnh anh đến bậc cuối cùng."
    k anxious "Sẽ đau à?"
    tl sad "Đau lắm. Nhưng là của anh."
    hide ken
    hide tl
    scene white
    with slow
    stop music fadeout 1.5
    call card("PHẦN HAI", "Mặt Trời Đen và\ntro bụi thực tại") from _call_card_2

    ## 1. Đội đặc nhiệm
    scene bg police_office
    play music "audio/memory.wav" fadein 1.0
    with slow
    "Bậc thang thứ nhất. Furedia, ba tuần trước."
    show kencop real at lft
    with med
    show kencop real neutral
    "Tôi là Ken. Hai mươi ba tuổi. Năm năm trong lực lượng cảnh sát, hệ ma thuật Đất."
    show kencop real determined
    "Trên bàn tôi là hai mươi sáu tấm ảnh người mất tích, và những bản báo cáo bị xé đi viết lại không biết bao nhiêu lần. Tất cả đều dẫn về một biểu tượng: Mặt Trời Đen. Black Sun."
    show flintcop real at rgt
    with med
    fc smile "Anh Ken, nghỉ giải lao chút đi! Cà phê, không đường, đắng như tính anh."
    kc confused "Lính mới, cậu mười tám tuổi. Đáng lẽ cậu phải ở nhà ngủ nướng."
    show kencop real smile
    fc blush "Ngủ thì ai trông anh? Với lại em có hệ Nước. Anh bị thương thì em chữa. Đội mình hoàn hảo."
    fc determined "Hôm nay chúng ta sẽ bắt hết bọn Black Sun chứ?"
    kc determined "Hôm nay chúng ta đưa hai mươi sáu người về nhà."

    ## 2. Mai phục
    scene bg hideout
    play music "audio/dread.wav" fadein .6
    with slow
    "Bậc thang thứ hai. Kế hoạch mai phục."
    show kencop real at lft
    show flintcop real at rgt
    with med
    show kencop real shocked
    show flintcop real scared
    "Chúng đã chờ sẵn. Đèn bật sáng cùng lúc ở cả bốn phía. Có kẻ phản bội, hay do tôi sơ hở? Tôi chưa bao giờ biết được."
    play sound "audio/gun.wav"
    $ fx("shake")
    kc angry "Đất mẹ, bao bọc!"
    show kencop real shocked
    "Bức tường đất trồi lên, đỡ cho Flint loạt đạn đầu. Tôi bắn đến viên cuối cùng. Trượt."
    kc angry "Chạy đi, Flint! Đó là mệnh lệnh!"
    fc crying "Em không chạy!"
    $ fx("white", "flash")
    scene black
    with med
    "Cậu ấy có thể đã thoát. Cậu ấy đã quay lại."

    ## 3. 72 giờ
    scene bg lab_cell
    play music "audio/lab.wav" fadein 1.0
    with slow
    "Bậc thang thứ ba, thứ tư, thứ năm. Bảy mươi hai giờ."
    show kentort at rgt
    show sci at lft
    with med
    show kentort neutral
    "Chúng muốn mật mã của trụ sở, tên người chỉ điểm, lộ trình tuần tra. Tôi cho chúng số hiệu của mình. Hết lần này đến lần khác."
    show kentort growl
    bs "Bẻ gãy hắn không được đâu. Tốt. Thứ không gãy được mới đáng để thí nghiệm."
    show kentort shocked
    bs "Ghi vào sổ: Mẫu số 013. Phong ấn ma thuật, bắt đầu huyết thanh Lang nhân."
    play sound "audio/alarm.wav"
    show kentort pained
    "Mũi kim đâm vào tủy sống. Tôi nghiến răng đến bật máu lợi. Tôi nghe xương mình kêu răng rắc, từng đốt một, như có ai đang mở từng cánh cửa bên trong."
    hide sci
    with med
    show kentort weary
    "Khi chúng đi khỏi, tôi nhìn qua tấm kính."
    show flintpris at lft
    with med
    show flintpris anxious
    show kentort sad
    "Mẫu số 012. Vòng cổ phong ấn cứ vài phút lại giật điện một lần. Vậy mà cậu ấy vẫn nói chuyện với những người trong lồng bên cạnh."
    fp determined "Mọi người cố thêm chút nữa nhé. Anh Ken của em mạnh lắm. Mình sẽ được về mà."
    show flintpris weary
    show kentort weary
    "Mỗi đêm, có một vệt nước nhỏ bò qua khe cửa, chạm vào chân tôi. Mát lạnh. Cơn sốt dịu đi."
    show kentort sad
    "Cậu ấy đã dành chút ma thuật cuối cùng để làm loãng chất độc trong máu tôi. Không phải trong máu mình."

    ## 4. Flint gục ngã
    "Bậc thang thứ mười."
    show sci at Transform(xcenter=.5, yalign=1.0)
    with med
    show kentort shocked
    show flintpris scared
    bs "Mẫu 013 chống thuốc nhờ nguồn nước từ phòng bên. Vậy thì dồn toàn bộ liều sang 012."
    kt enraged "Không... Tiêm cho tôi! TÔI BẢO TIÊM CHO TÔI!"
    fp crying "Anh Ken... đừng nhìn."
    $ fx("red", "alarm")
    scene bg lab_ruined
    show flintmon feral at mid
    play music "audio/dread.wav" fadein .4
    with med
    play sound "audio/growl.wav"
    "Cậu ấy phá tung tấm kính bằng chính cơ thể mình. Tiếng la hét chỉ kéo dài vài phút."
    show flintmon roar
    "Black Sun bỏ chạy. Chúng mang theo dữ liệu và để lại tất cả những thứ còn thở."
    show flintmon growl
    "Hai mươi sáu người. Rồi mười chín. Rồi không còn ai."
    show flintmon growl at rgt
    show kentort at lft
    with med
    show flintmon confused
    kt sad "Flint. Là tôi đây. Nhìn tôi này."
    $ fx("red", "slash")
    show flintmon feral
    show kentort shocked
    "Móng vuốt của cậu ấy xuyên qua ngực tôi."
    show flintmon horrified
    show kentort sad
    "Không đau như tôi tưởng. Tôi chỉ thấy đôi mắt cậu ấy. Bên trong cơn điên, vẫn có ai đó đang gào khóc."
    fm pained "GI—... GIẾT TÔI ĐI... ĐỪNG ĐỂ TÔI... LÀM HẠI AI NỮA."

    ## 5. Mũi kim cuối cùng
    "Bậc thang thứ mười hai."
    "Trên sàn, ngay cạnh tay tôi, có một ống thuốc bọn chúng bỏ lại. Thuốc thử nghiệm số 13."
    show kentort weary
    show flintmon growl
    think "Nếu tôi chết ở đây, cậu ấy sẽ cứ thế này mãi. Một mình."
    show kentort fierce
    "Không ai ép tôi cả. Không có kẻ áo choàng đen nào ở đó."
    window hide
    play sound "audio/heart.wav"
    pause 1.2
    "Tôi cầm lấy ống tiêm, và tự tay đâm nó vào tim mình."
    show kentort mutating
    with med
    $ fx("red", "heart")
    scene black
    with med
    stop music fadeout .5
    play sound "audio/howl.wav"
    blackt "Tâm trí tôi vỡ ra. Nó chạy trốn đến nơi cuối cùng còn hạnh phúc."
    blackt "Một đứa trẻ mười tuổi, có bức vẽ dán trên tường."
    blackt "Đứa trẻ đó không có thật."
    blackt "Mười ba cánh cửa là mười ba lần thuốc ngấm qua tim."
    blackt "Còn trong mê cung ấy, có người đã đi theo tôi suốt dọc đường. Mảnh lý trí cuối cùng của Flint."
    jump stab

label stab:
    call card("BẬC THANG THỨ MƯỜI BA", "Lời cảm ơn sau cuối") from _call_card_3
    scene white
    with Dissolve(1.5)
    play music "audio/ending.wav" fadein 3.0
    "Không gian trắng xóa."
    "Rồi mắt tôi quen dần. Đó là ánh sáng rọi xuống từ trần phòng thí nghiệm đã sập."
    scene bg lab_ruined at slowzoom
    with Dissolve(3.0)
    "Tôi cúi nhìn đôi tay nhỏ bé của mình."
    "Chúng không nhỏ bé. Chúng đầy lông lá, dài những móng vuốt đen."
    play sound "audio/heart.wav"
    "Và một bàn tay đang xuyên qua lồng ngực của Flint."
    show wolf real horrified at lft
    show flintmon pained at rgt
    with slow
    "Trong lòng bàn tay tôi có một thứ ấm áp, đang đập nhè nhẹ. Viên pha lê thứ mười ba."
    kw horrified "Flint..."
    show flintmon sad
    show wolf real sad
    "Con quái vật không gầm nữa. Hai vai nó chùng xuống. Đôi mắt nó trong veo, như lúc mười tám tuổi."
    fm sad "Cảm ơn... Ken. Anh đã giữ được lời hứa..."
    kw sad "Lời hứa nào? Tôi có giữ được gì đâu. Tôi không đưa được ai về nhà cả."
    fm sad "Anh... tìm thấy em rồi còn gì."
    show flintsoul at rgt
    hide flintmon
    with slow
    show flintsoul smile
    "Lớp vỏ quái vật bong ra từng mảng. Bên dưới là cậu lính mới tóc rối, đang mỉm cười."
    menu:
        "“Xin lỗi cậu.”":
            fs blush "Đừng. Anh xin lỗi thì em lại phải an ủi anh. Em mệt lắm rồi."
        "“Vườn hoa. Cậu còn nợ tôi một vườn hoa.”":
            fs smile "Anh... trồng hộ em nhé. Xấu thì phạt anh... mười vòng."
        "Im lặng, ôm lấy cậu ấy":
            show wolf real pained
            show flintsoul neutral
            "Bộ lông xám ướt đẫm. Cậu ấy vỗ vỗ lên lưng tôi, như dỗ một đứa trẻ."
    fs crying "Cảm ơn vì đã kết thúc cơn ác mộng này giúp em..."
    fs smile "Làm tốt lắm, Ken... Hãy sống tiếp..."
    show ash
    play sound "audio/ash.wav"
    show flintsoul smile at rgt, ashfade
    "Từ đầu ngón tay, rồi cánh tay, rồi mái tóc. Flint tan ra thành tro trắng."
    hide flintsoul
    "Đó là cái giá của huyết thanh. Đến cả thi thể cũng không còn."
    show wolf real pained
    "Móng vuốt của tôi khép lại, và không giữ được gì."
    hide ash
    show ashfall
    with slow
    jump last_question

label last_question:
    show wolf real sad at mid
    with slow
    "Không còn tiếng gào thét. Black Sun đã trốn thoát. Flint đã đi."
    "Chỉ còn một con quái vật cao ba mét đứng giữa đống tro bụi."
    "Trên sàn có một vũng nước đọng. Dấu vết cuối cùng của ma thuật Nước."
    show wolf real confused
    "Con quái vật quỳ xuống. Nó chạm tay vào mặt mình, và mặt nước cũng làm theo."
    play sound "audio/drip.wav"
    kw confused "Tôi... là Ken sao?"
    window hide
    menu:
        "Là đứa trẻ vẽ ông mặt trời màu đỏ." if masks["child"] >= 3:
            jump ending_child
        "Là người đã hứa đưa mọi người về nhà." if masks["cop"] >= 3:
            jump ending_cop
        "Là thứ mà chúng nên sợ." if masks["beast"] >= 3:
            jump ending_beast
        "(Không trả lời)":
            jump ending_silence

label ending_child:
    "Trong vũng nước, một đứa trẻ mười tuổi nhìn lên. Mặt nó lấm lem."
    kw sad "Em không có thật."
    show wolf real confused
    "Đứa trẻ" "Em biết. Nhưng bức vẽ thì có."
    show wolf real sad
    "Con quái vật gom tro vào chiếc áo rách. Nó làm việc đó bằng hai bàn tay khổng lồ, vụng về, cẩn thận để không rơi mất một hạt."
    scene bg rooftop_night
    with Dissolve(2.5)
    "Mùa xuân năm sau, trên sân thượng một trụ sở cảnh sát, người ta thấy một vườn hoa không biết ai trồng."
    "Mỗi đêm có một cái bóng rất lớn đến tưới nước."
    "Hoa không đẹp lắm. Sáng nào quanh sân cũng có dấu chân sói, chạy đúng mười vòng."
    $ finish = "child"
    jump finale

label ending_cop:
    show wolf real sad
    "Con quái vật nhặt lên từ đống tro một mảnh kim loại. Phù hiệu dính máu. F-L-I-N-T."
    kw determined "Báo cáo. Hai mươi sáu nạn nhân, không ai sống sót. Một cảnh sát hy sinh."
    kw growl "Tổ chức tội phạm vẫn đang lẩn trốn. Hồ sơ vụ án chưa khép lại."
    show wolf real determined
    "Nó cài chiếc phù hiệu lên bộ lông trên ngực, ngay phía trên trái tim. Kim đâm vào da. Nó để yên."
    scene bg rain_street
    show wolf real determined at mid
    with Dissolve(2.5)
    play sound "audio/howl.wav"
    "Ở Furedia, những kẻ mang biểu tượng Mặt Trời Đen bắt đầu biến mất từng tên một."
    "Người dân đồn rằng đó là một con sói cao ba mét. Nó không bao giờ chạm vào người vô tội."
    "Và mỗi khi trời mưa, những hạt nước lại rẽ ra quanh nó, như thể có ai đó vẫn đang che cho nó khỏi ướt."
    $ finish = "cop"
    jump finale

label ending_beast:
    show wolf real uncanny
    "Đôi mắt trong vũng nước ngả dần sang màu vàng."
    show wolf real feral
    beast "Ngươi không cần câu trả lời. Tên chỉ là sợi xích người khác đeo vào cổ ngươi."
    $ fx("quake", "quake")
    show wolf real roar
    "Móng vuốt đập xuống. Vũng nước bắn tung tóe. Không còn khuôn mặt nào nữa."
    hide wolf
    with med
    play sound "audio/howl.wav"
    "Đêm đó, căn cứ thứ hai của Black Sun bị san phẳng. Rồi căn cứ thứ ba. Rồi ngôi làng bên cạnh căn cứ thứ ba."
    "Không ai còn sống để hỏi nó là ai."
    scene black
    with Dissolve(2.0)
    "Đôi khi, trong giấc ngủ, nó nghe thấy tiếng nước chảy và một giọng nói trong trẻo gọi một cái tên."
    "Nó không nhớ đó là tên của ai."
    $ finish = "beast"
    jump finale

label ending_silence:
    "Không có ai trả lời."
    show wolf real sad
    "Con quái vật chờ. Nó chờ rất lâu, đầu hơi nghiêng, như thể vẫn còn một đốm sáng nào đó sắp lên tiếng."
    play sound "audio/drip.wav"
    "Một giọt nước rơi xuống từ trần nhà. Mặt nước gợn lên, rồi lặng đi."
    $ finish = "silence"
    jump finale

label finale:
    window hide
    $ hud_on = False
    $ reach_ending(finish)
    $ e = [x for x in ENDINGS if x[0] == finish][0]
    call screen ending_card(e[1], e[2]) with slow
    stop music fadeout 3.0
    scene black
    with slow
    if finish != "loop":
        blackt "MÊ CUNG VÔ TẬN\n\nCảm ơn bạn đã đi cùng Ken đến cánh cửa cuối cùng."
    return
