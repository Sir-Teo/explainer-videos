"""The narration in Chinese: each key is the beginning of an English line (see tools/zh_lines.py)."""

TITLE = "最后十分钟：吉姆利滑翔机"
CHAPTERS = {"Hook": "星期六傍晚，吉姆利", "Warning": "半小时前", "Tape": "一、一条黄色胶带", "Captain": "二、机长看到了什么", "Factor": "三、一点七七",
            "Ottawa": "四、第二次检查", "Glide": "五、六十五海里", "Landing": "六、只有一次机会", "After": "七、调查的结论"}

ZH = {
    # Hook
    "Saturday evening, the twenty-third of July": "一九八三年七月二十三日，星期六傍晚。在马尼托巴省的吉姆利，一条旧空军跑道的尽头，来看赛车的人家正坐在帐篷和房车外面。"
        "<bookmark mark='a'/>有个很大的东西正朝他们落下来，而且几乎没有声音。",
    "It is an airliner, less than four months old": "那是一架客机，交付还不到四个月。机上有六十九个人，而它的燃油已经用光了。",
    "How does a new airliner run out": "一架崭新的客机，怎么会飞到大陆中间就没油了？<bookmark mark='a'/>如果坐在最前面的那个人是你，接下来你该怎么办？",
    # Warning
    "Half an hour earlier, the same": "半小时前，同一架飞机正在一万两千多米的高空。这是加拿大航空一四三号航班，从蒙特利尔经渥太华飞往埃德蒙顿。"
        "驾驶它的是机长罗伯特·皮尔逊和副驾驶莫里斯·昆塔尔。按他们手里的每一个数字，机上的燃油都很充足。",
    "Then a warning. Fuel pressure is low": "这时，警告响了。左侧燃油压力低。也许只是一台油泵坏了，但皮尔逊没有等着看结果。"
        "<bookmark mark='w'/>他立刻转向一百二十海里外的温尼伯，开始下降。<bookmark mark='r'/>几秒钟后，第二个警告来了，这次是右侧。",
    "Within minutes, <bookmark": "几分钟之内，<bookmark mark='a'/>左发动机停了。他们开始准备用剩下的一台发动机降落。<bookmark mark='b'/>接着，驾驶舱里响起一个声音，两个人都不记得以前听到过。",
    "It means: all engines out": "它的意思是：所有发动机都停了。",
    "Nearly everything a pilot looks at": "在这架飞机上，飞行员要看的东西几乎都显示在电子屏幕上，而屏幕用的电来自发动机。<bookmark mark='a'/>所以屏幕也跟着黑了。"
        "<bookmark mark='b'/>剩下的只有一个罗盘，<bookmark mark='c'/>一个地平仪，<bookmark mark='d'/>一个空速表，<bookmark mark='e'/>还有一个高度表。",
    "It is a glider now": "现在，它是一架滑翔机了。高度一万零七百米，离温尼伯还有六十五海里，而他们受过的训练里，从来没有这一课。"
        "<bookmark mark='a'/>要弄明白他们怎么会落到这一步，得回到前一天，从一条黄色胶带说起。",
    # Tape
    "Edmonton, the night before": "埃德蒙顿，前一天夜里。例行检查时，一位名叫康拉德·亚连科的技师发现，三个燃油表全都不亮。",
    "Behind the gauges is a small": "燃油表背后是一台小计算机，<bookmark mark='a'/>它有两个通道，一个坏了，另一个可以接着工作。"
        "<bookmark mark='b'/>但这一台的第二通道有毛病，只要它通着电，燃油表就一直是黑的。",
    "Yaremko has seen this before": "亚连科以前见过这种情况，也知道怎么绕过去。<bookmark mark='a'/>他把给第二通道供电的断路器拔了出来。<bookmark mark='b'/>第一通道接手工作，燃油表亮了。",
    "Then he marks it, as he should": "然后他照规矩做好标记。<bookmark mark='a'/>断路器上贴一条黄胶带，<bookmark mark='b'/>燃油表上方再贴一条，并且在飞行日志里写下说明。",
    "Air Canada keeps one spare": "加拿大航空为所有新买的波音七六七只备了一台这样的计算机，而这一台眼下用不上。"
        "<bookmark mark='a'/>于是第二天早上，飞机就这样起飞了，先到渥太华，再到蒙特利尔。<bookmark mark='b'/>胶带一直贴着，断路器一直拔着，燃油表一路正常。",
    # Captain
    "Montreal, on Saturday afternoon": "星期六下午，蒙特利尔。两位机长在停车场附近碰面：一位刚把飞机开进来，另一位是皮尔逊，他要把飞机再开出去。",
    "They talk for a few minutes": "他们聊了几分钟。<bookmark mark='a'/>一个人记得，自己只是大致说了燃油系统有点问题。"
        "<bookmark mark='b'/>另一个人走的时候却认定，燃油表是坏的，而且从大陆那头一路坏到了这里。",
    "In the cockpit, meanwhile": "与此同时，在驾驶舱里，一位名叫让·韦莱的技师正对着日志里的说明发愁。<bookmark mark='a'/>为了测试系统，他把断路器推了回去，"
        "<bookmark mark='b'/>燃油表一下子黑了。<bookmark mark='c'/>这时加油车来了。他转身去忙加油，忘了把断路器再拔出来。",
    "So this is what the captain sees": "所以，机长坐下来时看到的是这些。<bookmark mark='a'/>不亮的燃油表。<bookmark mark='b'/>断路器上的胶带。<bookmark mark='c'/>日志里的说明。"
        "<bookmark mark='d'/>每一条线索都跟他已经相信的事对得上：燃油表坏了一整天，上一班机组就是这么飞过来的。<bookmark mark='e'/>可事实并非如此。",
    "There is a rule for this": "这种情况是有规定的。<bookmark mark='a'/>三个燃油表，至少要有两个正常。皮尔逊知道这条规定。"
        "<bookmark mark='b'/>他后来作证说，有人告诉他，维修部门已经批准飞机放行。<bookmark mark='c'/>调查发现，根本没有人批准过。",
    # Factor
    "With no gauges, there is an older way": "没有燃油表，还有一个更老的办法，可以知道飞机上有多少油。走到机翼下面去。",
    "A measuring stick slides out": "从油箱底部可以抽出一根量油尺。<bookmark mark='a'/>先读出油有多少厘米深，<bookmark mark='b'/>再查一张印好的表，换算成升。这一步很顺利：七千六百八十二升。",
    "But an aircraft is not planned in litres": "可是飞行计划算的不是升，是重量。今晚这趟航班需要两万两千三百千克燃油。<bookmark mark='a'/>所以还得知道一件事：一升燃油有多重？",
    "The answer they are given": "他们得到的答案是，一点七七。<bookmark mark='a'/>对公司里那些老机型来说，这个数字是对的。<bookmark mark='b'/>一升燃油重一点七七磅。"
        "<bookmark mark='c'/>但这是加拿大航空第一种用千克计量的飞机，而换成千克，一升燃油大约只有零点八。",
    "Nobody says the word pounds": "没有人提到“磅”这个字。<bookmark mark='a'/>七千六百八十二乘以一点七七，等于一万三千五百九十七。他们写下的单位是千克。"
        "<bookmark mark='b'/>那么还差八千七百。<bookmark mark='c'/>再除以一点七七，<bookmark mark='d'/>于是要了五千升。<bookmark mark='e'/>其实他们需要两万升。",
    "Four people work on that sum": "算这笔账的一共有四个人。<bookmark mark='a'/>一位技师写到纸都不够用了。<bookmark mark='b'/>另一位放弃了。<bookmark mark='c'/>昆塔尔做了乘法，"
        "<bookmark mark='d'/>皮尔逊用计算尺核对了一遍。<bookmark mark='e'/>他认为计算正确，也确实正确。<bookmark mark='f'/>错的不是算术，而是那个谁也没有写下来的单位。",
    "So this is what they thought": "所以，离开蒙特利尔的时候，他们以为自己有这么多油：两万两千多千克。<bookmark mark='a'/>而实际有的，是这么多。一万。",
    # Ottawa
    "Before Edmonton there is a stop": "去埃德蒙顿之前要在渥太华停一站，皮尔逊让人把燃油再量一遍。<bookmark mark='a'/>一万一千四百三十升。"
        "<bookmark mark='b'/>乘以一点七八，两万出头。<bookmark mark='c'/>跟他们预料的一样，所以没有再加油。",
    "<bookmark mark='a'/>Two checks, in two": "<bookmark mark='a'/>两座城市，两次检查，结果互相吻合。这看上去像是铁证。<bookmark mark='b'/>可是两次检查都把磅当成了千克，所以不管算得对不对，它们都会吻合。",
    "So Flight one forty-three takes off": "就这样，一四三号航班起飞前往埃德蒙顿，油量照常一点点下降。<bookmark mark='a'/>飞到红湖上空，路程大约过半，按账面上的数字，还剩十一吨。"
        "<bookmark mark='b'/>而油箱里，什么也没有了。",
    # Glide
    "Back in the air, with no engines": "回到空中，发动机都停了。它还能飞多远？飞行手册里没有一页讲过两台发动机全停该怎么办。",
    "We can work it out now": "现在我们可以算一算。它每下降一公里，大约能向前滑十二公里。<bookmark mark='a'/>从这里出发，不管朝哪个方向，都是七十海里。"
        "<bookmark mark='b'/>温尼伯在六十五海里外。纸面上刚刚够，可是没有给风、转弯和失误留下一点余地。",
    "Pearson has to choose a speed": "皮尔逊得选一个速度。<bookmark mark='a'/>这个数字手册里也没有，他只能凭经验猜：两百二十节。<bookmark mark='b'/>小罗盘很难看清，他就对着云顶来保持方向。"
        "<bookmark mark='c'/>不过，有一件事很走运。皮尔逊业余时间就开滑翔机。",
    "Nothing on the panel says how fast": "仪表板上已经没有东西能告诉他们下降得有多快。于是昆塔尔自己做了一件仪表。<bookmark mark='a'/>他向温尼伯的管制员询问距离，再跟高度对在一起。"
        "<bookmark mark='b'/>然后再问一次，又一次。<bookmark mark='c'/>这条线落地落得太早了。他们到不了温尼伯。",
    "Every minute, the circle": "每过一分钟，他们能到达的圈子就小一点。<bookmark mark='a'/>但昆塔尔知道另一条跑道，他在空军服役时就驻扎在那里：吉姆利。"
        "<bookmark mark='b'/>八点三十二分，在离它十二海里的地方，皮尔逊转弯了。",
    "What neither of them knows": "他们俩都不知道的是，空军早就撤走了。那条跑道的另一头现在是赛车道，而这个周末，正好有比赛。",
    # Landing
    "Now the problem is the other way": "现在，问题反过来了。他们太高，也太快，而没有发动机，就放不出襟翼来减速。<bookmark mark='a'/>滑翔机也没法复飞再来一次。机会只有一次。",
    "They let the wheels fall": "他们让起落架靠自身的重量落下去。<bookmark mark='a'/>两侧的主轮锁住了。<bookmark mark='b'/>前轮没有。",
    "So Pearson does something": "于是皮尔逊做了一件滑翔机飞行员会做、而客机飞行员不会做的事。他把舵和副翼往相反的方向打。<bookmark mark='a'/>机头偏向一边，"
        "<bookmark mark='b'/>机翼向另一边倾斜，<bookmark mark='c'/>整架飞机侧着身子迎风。它下降得很陡，速度却没有增加。",
    "One wing points at the ground": "一侧的机翼指着地面。飞得越慢，操纵就越迟钝。他就这样压着，一路往下，直到最后一刻，才把飞机摆正。",
    "The nose drops onto the concrete": "机头砸在了水泥跑道上，而这也是一种运气。这是他们最好的刹车。",
    "Because at the far end": "因为在跑道的那一头，就是那些帐篷。",
    "It stops before it reaches": "它在撞上他们之前，停住了。",
    # After
    "There is a little smoke": "机头冒着一点烟，赛车场的人拿着灭火器跑了过来。机尾翘得太高，后面的滑梯几乎是垂直挂着的，有几个人往下滑的时候受了点轻伤。"
        "<bookmark mark='a'/>六十九个人，全都走了出来。地面上的人也都平安无事。",
    "The inquiry sat for sixty-five days": "调查委员会开了六十五天的听证会，听取了一百二十一名证人的证词。他们找到的是一根链条。<bookmark mark='a'/>不在手边的备用计算机。"
        "<bookmark mark='b'/>被推回去的断路器。<bookmark mark='c'/>两个人记忆不同的谈话。<bookmark mark='d'/>没有写明单位的数字。"
        "<bookmark mark='e'/>随便断开其中一环，这大概就是一趟普普通通的周六航班。",
    "The judge wrote that it was important": "法官写道，重要的是，不能只去责怪那几个直接参与其中的人，而不往更深处看，去看航空公司、监管部门和制造商。"
        "<bookmark mark='a'/>他也给了机组应得的评价：是他们的本领，避免了一场大灾难。",
    "The aircraft was repaired": "飞机修好了，又飞了将近二十五年。最后一次飞行，它去的是加利福尼亚的一片沙漠，机上有两位乘客跟它很熟：罗伯特·皮尔逊和莫里斯·昆塔尔。",
    "And the number was never wrong": "而那个数字，从来没有错。<bookmark mark='a'/>就是一点七七。<bookmark mark='b'/>它只是没有说明，是一点七七什么。",
}
