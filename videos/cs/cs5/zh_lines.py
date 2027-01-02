"""Chinese narration for cs5: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第5部分：存储与时间"

CHAPTERS = {
    "Hook": "会记忆的电路",
    "Feedback": "1. 反馈",
    "Dynamics": "2. 两个势阱与一个鞍点",
    "FlipFlop": "3. 锁存器、触发器与时钟",
    "Timing": "4. 时钟能有多快？",
    "Meta": "5. 亚稳态",
    "Fsm": "6. 有限状态机",
    "Nerode": "7. 机器与语言",
    "Lfsr": "8. 计数器与移位寄存器",
    "RegFile": "9. Pebble 的寄存器堆",
    "Sram": "10. 静态存储器",
    "Dram": "11. 动态存储器",
    "Rowhammer": "12. 当存储器泄漏时",
    "Logic": "13. 时钟，以及作为逻辑的存储器",
    "History": "14. 芯片之前的记忆",
    "Frontier": "15. 前沿：保护存储器",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Somebody rides the train every day without a ticket. You can't check everyone.":
        "有人天天坐火车不买票。你不可能查每一个人。<bookmark mark='a'/>那就在心里抛个硬币：五十个乘客里，碰运气查一个。<bookmark mark='b'/>单看哪一天，他几乎肯定能混过去。坐上五百次，他几乎肯定混不过去。<bookmark mark='c'/>这办法花费很少，也不用记任何东西。但几乎肯定，不等于肯定。要是漏掉一次就全完了呢？",
    # ------------------------------------------------------------------ the opening
    "Stand in front of a cliff and shout a phone number. A moment later it comes back to you.":
        "站在悬崖对面，大声喊出一个电话号码。过一会儿，它传了回来。<bookmark mark='a'/>你一听到就再喊一遍，它又会传回来。<bookmark mark='b'/>你没有写下来，也没有用心去记。号码存在空气里，在你和岩壁之间的某个地方。<bookmark mark='c'/>最早的计算机里，有一台就是这样存数字的。",
    # ------------------------------------------------------------------ the opening
    "An orchestra of a hundred follows one stick.":
        "一百人的乐团跟着一根指挥棒。<bookmark mark='a'/>每个人都踩着拍子动，谁也不用问。但拍子再快，也快不过最难的那一段。<bookmark mark='b'/>再看四个朋友抬着一张床下楼梯。没有指挥棒，也没有拍子。他们只说：好了吗？好了。走。<bookmark mark='c'/>几乎每块芯片都是乐团。能不能造一块像抬床那样工作的？",
    # ------------------------------------------------------------------ the opening
    "Your neighbour slams a door, and nothing happens.":
        "邻居重重关了一下门，什么也没发生。<bookmark mark='a'/>他们关了十万下，你墙上的一幅画掉了下来。<bookmark mark='b'/>他们从没进过你家，也没碰过那幅画。中间那堵墙本该把你们隔开，对举止正常的人，它也做到了。<bookmark mark='c'/>现在，假设那位邻居知道那幅画，而且是故意的。",
    # ------------------------------------------------------------------ the opening
    "Write your name in wet sand at the edge of the sea.":
        "在海边的湿沙上写下你的名字。<bookmark mark='a'/>不到一分钟，浪就把它抹平了。<bookmark mark='b'/>但只要在它消失之前再描一遍，你可以让它在那里留一下午。用这种办法留住名字很傻。可是沙子便宜，而且整片沙滩都是。<bookmark mark='c'/>几乎每台计算机的主存都是这样工作的。那么它得多久把所有东西重写一遍？",
    # ------------------------------------------------------------------ the opening
    "There are eighty thousand seats in a big stadium, and you find yours in a few minutes.":
        "大体育场有八万个座位，你几分钟就能找到自己的。<bookmark mark='a'/>你不会一个一个地试。票上写着排和座。<bookmark mark='b'/>于是你先走到那一排，再沿着它走过去。两段短路，不用找。<bookmark mark='c'/>有几百万个单元的存储器，也是这样找到其中一个。可是每个座位上坐的是什么呢？",
    # ------------------------------------------------------------------ the opening
    "A carpenter doesn't walk to the shed for every screw.":
        "木匠不会为了每颗螺丝都跑一趟库房。<bookmark mark='a'/>这一分钟要用的几样东西，就在围裙口袋里，伸手就到。<bookmark mark='b'/>围裙里装十六样东西，不是一万六千样。快就快在这里：你从来不用找。<bookmark mark='c'/>处理器也系着一条围裙。它每秒往里面伸手几十亿次，一次拿两样，同时放回第三样。",
    # ------------------------------------------------------------------ the opening
    "Press shuffle, and fifteen songs come out in a jumbled order, each of them once.":
        "按下随机播放，十五首歌乱着顺序放出来，每首恰好一次。<bookmark mark='a'/>你会想，播放器得有一张清单，或者一对骰子。<bookmark mark='b'/>假设都没有。它只有四个比特，每次挪一格，再加一个门。<bookmark mark='c'/>这就足够走遍全部十五首，没有一首重复，顺序看上去像碰运气。这么一点东西，怎么能做到这么多？",
    # ------------------------------------------------------------------ the opening
    "A friend reads you a long number, one digit at a time, and at the end you must say whether it divides by three.":
        "朋友给你念一个很长的数，一次一位，最后你得说出它能不能被三整除。<bookmark mark='a'/>要把它写下来吗？它可能有一千位。<bookmark mark='b'/>你听到的大部分都可以扔掉。但不能全扔。<bookmark mark='c'/>所以谜题来了：脑子里最少要留住什么？又怎么能肯定，没有人能记得更少？",
    # ------------------------------------------------------------------ the opening
    "A door has two buttons, zero and one. It opens when it sees one, zero, one, one.":
        "一扇门有两个按钮，零和一。看到一、零、一、一，它就打开。<bookmark mark='a'/>一只猴子跑来，把按钮按了几十下。门该开吗？<bookmark mark='b'/>这把锁可以把装好以来的每一次按键都记下来。<bookmark mark='c'/>但没有必要。它只需要知道，密码已经对上了几位。要记的东西很少，但已经够了。",
    # ------------------------------------------------------------------ the opening
    "You run for a train as the doors are closing.":
        "车门正在关，你冲向火车。<bookmark mark='a'/>几乎每一次，你要么上去了，要么没上去。<bookmark mark='b'/>但偶尔，门会夹住你的外套。这时你两边都不是，车开不了，谁也说不准要多久。<bookmark mark='c'/>按键什么时候来，由不得计算机，有时正好赶在门关上的那一刻。那时计算机会怎么办？",
    # ------------------------------------------------------------------ the opening
    "How long should the green light last at a crossing?":
        "过马路的绿灯应该亮多久？<bookmark mark='a'/>一个少年只要四秒。<bookmark mark='b'/>这没有用。绿灯得等可能过马路的人里最慢的那一个，再多留一点时间保险。<bookmark mark='c'/>每台计算机的每个时钟，都得有人这样算一遍。差一丝一毫，车流开动的时候，就还有人在路中间。",
    # ------------------------------------------------------------------ the opening
    "To lift a boat from a low river to a high one, you can't just open a gate. The water would rush straight through.":
        "要把船从低处的河送到高处的河，不能只开一道闸门。水会一下子冲过来。<bookmark mark='a'/>所以船闸有两道门，而且从不同时打开。<bookmark mark='b'/>船从第一道门进来，门在它身后关上。<bookmark mark='c'/>然后第二道门才打开。一条船，走一步。要让比特在计算机里一步一步地走，造的也是这样的东西。",
    # ------------------------------------------------------------------ the opening
    "Two people meet in a narrow corridor. Both step to the left. Both step to the right. Both say sorry.":
        "两个人在窄窄的走廊里迎面碰上。都往左让。都往右让。都说对不起。<bookmark mark='a'/>这支舞你也跳过。最后总有人稍稍偏向一边，你们就过去了。<bookmark mark='b'/>通常一秒钟就好。但没有哪条规律保证它。<bookmark mark='c'/>两个人越是势均力敌，拖得就越久。锁存器跳的正是这支舞，只不过用的是电压。",
    # ------------------------------------------------------------------ the opening
    "Stand two playing cards on a table, and lean one against the other.":
        "在桌上立两张扑克牌，让它们互相靠着。<bookmark mark='a'/>哪一张都没法单独站住。每一张站得住，只是因为另一张站着。<bookmark mark='b'/>把手拿开，它们还立着。没有人扶，它们自己保持着这个样子。<bookmark mark='c'/>两个门能不能也这样互相撑着，把一个一或者零留住？",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "Next time: we put it all together. We have gates, adders, registers and memory. Part 6 wires them into Pebble, a complete thirty-two-bit computer built from NAND gates. It fetches its own instructions from memory and carries them out, one after another. And the first thing it runs is a program more than two thousand years old.":
        "下一次：把这一切装到一起。我们已经有了门、加法器、寄存器和存储器。第6部分把它们接成 Pebble，一台完全由与非门搭成的三十二位计算机。它自己从存储器里取出指令，一条接一条地执行。而它最先运行的，是一个两千多年前的程序。",
    # ------------------------------------------------------------------ the opening
    "There are seven problems, with full solutions in the notes. Pause on any of them. The sixth asks you to build something with our circuit library. The last one, with the star, is research: prove that a toy tracker never misses a hammered row, and then ask what a real one would also have to worry about.":
        "一共七道题，笔记里有完整解答。随时暂停。第六题请你用我们的电路库造点东西。最后一题带星号，是研究题：证明一个玩具追踪器绝不会漏掉被锤打的行，再问一问，真实的追踪器还要操心什么。",
    # ------------------------------------------------------------------ the opening
    "In practice, chip designers have special tools that check every place where a signal crosses from one clock to another. Servers use memory that repairs a single flipped bit by itself, and they keep sweeping through it, looking for more. And machines with a few states are everywhere: in washing machines, in network connections, in the programs that read other programs.":
        "在实践中，芯片设计者有专门的工具，检查信号从一个时钟跨到另一个时钟的每一处地方。服务器用的内存能自己修好一个翻转的比特，还不停地扫过全部内容，寻找更多。而只有几个状态的机器到处都是：洗衣机里，网络连接里，读别的程序的程序里。",
    # ------------------------------------------------------------------ the opening
    "You'll meet all of this again. In Part 6 the registers and the clock become a working computer. Part 9 is about hiding how slow this cheap memory is. The machines with a handful of states come back in Part 12, when we ask what they can never do. The shift registers return to catch errors, and to keep secrets. And Rowhammer comes back as a way to break into things.":
        "这一切你都会再遇到。在第6部分，寄存器和时钟会变成一台能工作的计算机。第9部分讲的是，怎样掩盖这种便宜的存储器有多慢。只有几个状态的机器会在第12部分回来，那时我们要问，什么是它们永远做不到的。移位寄存器会回来抓错误、守秘密。而行锤会作为一种入侵的手段回来。",
    # ------------------------------------------------------------------ the opening
    "So where does this stand?":
        "那么现在走到哪一步了？<bookmark mark='a'/>2021年和2023年，研究者发现，破坏能影响到更远的行，而且让一行长时间开着，翻转会更容易。<bookmark mark='b'/>2024年，DDR5 内存标准加入了一种叫 PRAC 的机制。每一行都有一个计数器，芯片还可以要求暂停。它有多安全，仍然取决于细节。<bookmark mark='c'/>2024年的另一个设计 CoMeT，用一种巧妙的“草图”来计数，有时会数多，但按它自己的规则，绝不会数少。代价是多做一些刷新。<bookmark mark='d'/>截至2026年11月，一个好的研究问题是：怎样证明一套完整的防护真的有效。2026年6月一篇叫 AutoPRAC 的预印本报告说，自动检查器在一个提议的 PRAC 设计里发现了缺陷。这是他们的说法，我们没有核实。大家想要的是一个证明，而且代价是芯片付得起的。",
    # ------------------------------------------------------------------ the opening
    "The other way is to count. A counter for every row would mean millions of them. But we only care about the rows that are opened very often, and in 1982 Jayadev Misra and David Gries found a way to catch those with a handful of counters.":
        "另一种办法是计数。每行一个计数器，就要几百万个。但我们只关心那些被打开得特别频繁的行。1982年，杰亚德夫·米斯拉和大卫·格里斯找到了办法，用几个计数器就能抓住它们。<bookmark mark='a'/>准备 k 个计数器。一行如果已经有计数器，就加一。没有的话，给它一个空闲的。如果没有空闲的，所有计数器都减一，减到零的就腾出来。刷新过一行的邻居之后，也把它的计数器腾出来。<bookmark mark='b'/>计数器每集体减一次，就有 k 加一次打开互相抵消。这不可能经常发生，所以没有哪个计数会比真实值低很多。<bookmark mark='c'/>于是，计数到了上限的一半，就刷新邻居。对 W 次打开，只要计数器够多，至少二 W 除以 T 个，在这个模型里就没有哪一行能悄悄到达上限。<bookmark mark='d'/>按2014年的上限，每个存储体二十个计数器就够了。一万次的时候，要二百七十七个。一千次的时候，将近三千个。2020年一个叫 Graphene 的设计用的就是同样的想法，还处理了我们这个玩具没有考虑的现实细节。",
    # ------------------------------------------------------------------ the opening
    "The simplest defence came with the discovery itself: toss a coin.":
        "最简单的防护和这个发现一起提出来：抛硬币。<bookmark mark='a'/>每打开一行，就以一个很小的概率 p 刷新它的邻居。这是我们简化过的版本。<bookmark mark='b'/>攻击者要赢，就得连续打开 T 次，中间一次刷新也没有。这个概率是一减 p，自己乘自己 T 次，缩小得非常快。<bookmark mark='c'/>要小到什么程度？假设每个存储体，一整年里我们只允许百分之一的出事机会。把一年里这种倒霉的连续可能结束的每个时刻都数上，再乘以一次的概率。即使这些连续彼此重叠，这也是个安全的高估。<bookmark mark='d'/>如果要打开十三万九千次才能翻转一个比特，p 大约取万分之三就行。一万次的时候，大约百分之零点四。一千次的时候，将近百分之四，这些额外的刷新就开始让你付出代价了。这是个模型，有它自己的假设。它不能为真实的芯片作保证。",
    # ------------------------------------------------------------------ the opening
    "Rowhammer has become an arms race, and the numbers show who's winning.":
        "行锤已经变成一场军备竞赛，数字说明谁占上风。<bookmark mark='a'/>2014年，要激活十三万九千次才能翻转一个比特。到2020年，一项研究关掉防护，测了一千五百多块芯片，发现有些较新的在一万次左右就撑不住了。最弱的一块，九千六百次就翻转了，由两侧的两行分摊。<bookmark mark='b'/>更小的单元存的电荷更少，彼此也靠得更近。许多较新的芯片更弱，虽然不是每一块都这样。<bookmark mark='c'/>而攻击者有的是本钱。如果没有别的事妨碍，两次刷新之间，有时间做将近一百四十万次激活。<bookmark mark='d'/>这是所需次数的一百多倍。",
    # ------------------------------------------------------------------ the opening
    "The explanation is a small, strange kind of arithmetic. There are only two numbers, and one plus one is zero. That's exactly what an exclusive-or gate does.":
        "解释它的，是一种小小的、奇怪的算术。只有两个数，而且一加一等于零。这正是异或门做的事。<bookmark mark='a'/>把四个比特读成一个多项式：几个一，几个 x，几个 x 平方，几个 x 立方。把同一个门换一种接法，也就是所谓的伽罗瓦形式，看起来最清楚。<bookmark mark='b'/>每一次滴答，都把多项式乘以 x，所以每个比特往上挪一位。如果有一个从顶上掉出去，一条规则会把它放回下面：x 的四次方等于 x 立方加一。就像钟面，过了十二又回到一。<bookmark mark='c'/>所以这个寄存器只是在依次数 x 的各次幂，某个幂又回到一的时候，它就开始重复。两种接法，重复的周期一样长。<bookmark mark='d'/>规则选得好，也就是所谓“本原”的，x 的幂就会走遍除了全零以外的每一种样子。所罗门·戈洛姆在二十世纪五十年代弄清了这些，从那以后，这种寄存器一直在产生编码、密码和测试图样。",
    # ------------------------------------------------------------------ the opening
    "You can find those groups by taking a machine and splitting its states.":
        "要找到这些组，可以拿一台机器，把它的状态不断拆分。<bookmark mark='a'/>先分成两块：说“是”的状态，和说“不是”的状态。<bookmark mark='b'/>然后问同一块里的每个状态：读到零，或者读到一，你去哪一块？如果两个状态回答不同，它们就不可能相同，把它们拆开。这里一和四表现一样，二和五也一样，但和一、四不同。所以这一块分成两半。<bookmark mark='c'/>一直做下去，直到再也拆不开。剩下三块：零和三，一和四，二和五。这正好是三种余数。<bookmark mark='d'/>把每一块变成一个状态，就得到最小的机器。这是爱德华·摩尔的方法。1971年，约翰·霍普克罗夫特找到了一个快得多的。在文本里搜索模式的工具用的就是这样的想法，虽然并不是每一个都去找最小的机器。",
    # ------------------------------------------------------------------ the opening
    "In the 1950s John Myhill and Anil Nerode found a way to answer that without looking at any machine.":
        "二十世纪五十年代，约翰·迈希尔和阿尼尔·内罗德找到了回答的办法，连机器都不用看。<bookmark mark='a'/>取一个数的两种开头。假如不管后面接什么数字，两者的答案总是一样。那就没有必要区分它们。称它们等价。<bookmark mark='b'/>现在把所有可能的开头这样分组。定理说：只有组数有限，有限的机器才能胜任，而且最小的机器正好每组一个状态。<bookmark mark='c'/>为什么？两个开头如果在不同的组，就有某个结尾能把它们分开，所以机器必须让它们处在不同的状态。这就是说，状态至少和组一样多。而这些组本身就是一台机器：读一个数字，就从一组走到另一组。<bookmark mark='d'/>对三的倍数，要紧的只有余数：零、一或二。三个组，所以三个状态就够了。我们那台六个状态的机器，多了三个。",
    # ------------------------------------------------------------------ the opening
    "Surely somebody can build a better flip-flop, one that never gets stuck? No. And there's a reason.":
        "总有人能造出更好的、永远不会卡住的触发器吧？不能。而且有道理可讲。<bookmark mark='a'/>把锁存器做决定要用的时间，对着输入变化的时刻画出来。离滴答远的时候，很快。近一些，慢一些。而在某一个关键时刻，没有任何上限。<bookmark mark='b'/>莱斯利·兰波特把这叫做布里丹原理，论文写于1984年，发表于2012年。名字来自那头驴：它正好站在两堆干草的中间，结果饿死了。论证是这样的。一种输入通向零，另一种通向一，而电路对中间的一切都平滑地作出反应。所以在中间某处，有一种输入两边都不通向，不管你愿意等多久。<bookmark mark='c'/>风险没法消除。只能把它变得小到荒唐，那两个触发器做的就是这件事。",
    # ------------------------------------------------------------------ the opening
    "The cure is cheap. <bookmark mark='a'/> Pass the outside signal through two flip-flops in a row. The first one may get stuck in the middle. But nobody looks at it until the next tick, a whole cycle later, and then only the second flip-flop does. <bookmark mark='b'/> That one extra cycle gives it far longer to make up its mind. And every bit of waiting multiplies your safety. So instead of failing every ten hours, it fails about once in ten to the eighteen years. That's hundreds of millions of times the age of the universe, for one cycle of delay. <bookmark mark='c'/> This works for a single bit. If you do it to each wire of a whole number separately, the bits can arrive on different ticks and the number is garbled, so that needs other tricks. Thomas Chaney and Charles Molnar measured all this in 1973. For years before that, many engineers had refused to believe it happened at all.":
        "解决办法很便宜。<bookmark mark='a'/>让外来的信号接连通过两个触发器。第一个可能会卡在中间。但在下一次滴答之前，没有人看它，那已经是一整个周期以后，而且只有第二个触发器会看。<bookmark mark='b'/>这多出来的一个周期，给了它长得多的时间拿定主意。而每多等一点，安全性就翻上几倍。于是它不再是每十小时出错一次，而是大约十的十八次方年一次。那是宇宙年龄的几亿倍，代价只是一个周期的延迟。<bookmark mark='c'/>这适用于单个比特。如果对一整个数的每根线分别这样做，各个比特可能在不同的滴答到达，数就乱了，所以那需要别的办法。托马斯·钱尼和查尔斯·莫尔纳在1973年测量了这一切。在那之前的许多年里，不少工程师根本不相信会有这种事。",
    # ------------------------------------------------------------------ the opening
    "One more thing. The clock's tick travels along wires too.":
        "还有一件事。时钟的那一下滴答，也是沿着导线走的。<bookmark mark='a'/>所以它到达有些寄存器会比别的稍晚。这个差叫时钟偏斜。如果第二个寄存器的滴答来得晚，数据就有更多时间赶到，这是好事。<bookmark mark='b'/>但还有第二条规则，晚到对它是坏事。最快的信号不能来得太早，把第二个寄存器还在接收的值给盖掉。<bookmark mark='c'/>注意第二条规则里少了什么：时钟周期的长度。信号太慢，可以把时钟放慢。信号太快，世界上没有哪个时钟救得了你。这块芯片就是坏的。所以设计者在太快的路径里加入延迟，还精心搭起导线的树，让那一下滴答在几皮秒之内到达几十亿个晶体管。",
    # ------------------------------------------------------------------ the opening
    "An open latch is a problem if its output feeds back into its own input. While the door is open, the signal can race round and round.":
        "如果一个打开的锁存器，输出又接回自己的输入，就麻烦了。门开着的时候，信号会一圈一圈地跑。<bookmark mark='a'/>所以用两个锁存器排成一列，就像船闸的两道门。时钟低的时候，第一个，叫主锁存器，跟着 D 走；第二个，从锁存器，保持不动。时钟上升时，第一个关上，把 D 关在里面。第二个打开，把这个值交给 Q。<bookmark mark='b'/>它们从不同时打开，至少理想情况是这样。在真实的芯片里，设计者得保证这一点。这里是模拟结果。只要 D 在上升沿前后稳定，Q 就在沿后不久取到它的值。<bookmark mark='c'/>这就是边沿触发的触发器。它把平滑流动的时间变成一步一步。",
    # ------------------------------------------------------------------ the opening
    "That latch has two inputs, and a combination you must never use. Here's how to get rid of both problems.":
        "那个锁存器有两个输入，还有一种绝不能用的组合。这样就能把两个问题都去掉。<bookmark mark='a'/>只用一个数据输入 D，和一个使能 E。置位信号来自 D，复位信号来自 D 的反面，而且只有 E 是一的时候才算数。所以只要输入稳定，就不可能同时要求两件事。<bookmark mark='b'/>把 E 想成一扇门。门开着，Q 跟着 D 走，慢几个门延迟。门一关，Q 就留住那一刻的 D，之后 D 爱怎么变都行。在真实的电路里，关门前后 D 得稳住一小会儿。这就是 D 锁存器，这里是逐门模拟的。",
    # ------------------------------------------------------------------ the opening
    "Zoom in on that middle point, because everything is decided there.":
        "把中间那个点放大，因为一切都在那里决定。<bookmark mark='a'/>靠得这么近，方程几乎变成直线，用这个小矩阵就能描述。<bookmark mark='b'/>它有两个特殊的方向。沿着对角线，两个电压一起动，那个数是负四。共同的移动会慢慢消失。横穿对角线的，是两个电压的差，那里的数是正二。任何不平衡都会变大，而且越大，长得越快。<bookmark mark='c'/>那么锁存器要多久才能决定？这取决于一开始偏离平衡多远。偏得稍多一点，很快。非常接近完美的平衡，就要更久。而且没有上限：起点越近，时间越长。更好的电路能让它快一些，但永远不会快到零。",
    # ------------------------------------------------------------------ the opening
    "Two gates in a loop make a memory. Put three inverters in a loop, and you get something else.":
        "两个门接成环，就是存储器。三个反相器接成环，得到的是另一种东西。<bookmark mark='a'/>每一个都想让自己的输出和输入相反。绕过奇数个再回来，你就和自己矛盾了。所以在我们的模型里，这个环永远停不下来。一个变化绕着它一圈一圈地追。每个信号每三个门延迟翻转一次，六个门延迟重复一次。真实的环也会这样，只要它的门放大得足够。<bookmark mark='b'/>它叫环形振荡器。芯片厂用它测量新工艺有多快。它是个便宜的时钟。而它那微小的、无法预测的抖动，是处理器取得真随机数的来源之一。",
    # ------------------------------------------------------------------ the opening
    "Here is the latch again. Its inputs are called S bar and R bar, for set and reset. The bar means the input acts when it's zero.":
        "还是那个锁存器。它的输入叫 S 非和 R 非，代表置位和复位。上面那一横表示，输入为零时才起作用。<bookmark mark='a'/>与非门只要有一个输入是零，就输出一。所以把 S 非拉到零，Q 就变成一。这时下面的门看到两个一，它的输出 Q 非就是零。这个零绕回来，把 Q 稳在一。<bookmark mark='b'/>现在松开 S 非。什么都没变。Q 非还是零，让 Q 一直是一。锁存器记得自己被置位过。<bookmark mark='c'/>把 R 非拉到零，同样的事反过来发生。Q 变成零，松手以后也不变。<bookmark mark='d'/>有一件事是禁止的：两个都拉到零。这时两个输出都是一，没有任何意义。如果两个同时松开，锁存器就不知道该往哪边倒了。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "Press a doorbell and it rings. Let go and it stops.":
        "按下门铃，它响；松手，它停。<bookmark mark='a'/>再按笔记本电脑的电源键，它开机。<bookmark mark='b'/>再按一次同一个键，它关机。同一根手指，同一个按键，结果却不同。<bookmark mark='c'/>门铃只知道此刻发生了什么。笔记本却必须记得自己上次做了什么。<bookmark mark='d'/>可是计算机是用开关搭成的，而开关一松手就忘了。那么，怎样用没有记忆的零件造出记忆？",
    # ------------------------------------------------------------------ Hook
    "Every circuit in Parts 3 and 4 had the same limitation.":
        "第3和第4部分的每个电路都有同一个局限。<bookmark mark='a'/>它的输出只取决于此刻的输入。改变一个输入，几个门延迟之后，旧的答案就消失得无影无踪。加法器记不住上一个和，这样的电路不能计数、不能等待，也不能一步步执行程序。<bookmark mark='b'/>计算机必须记忆：程序、数据，以及它执行到程序的哪里。这一部分讲的是，由同样的门搭成的电路怎样留住一个位，以及记忆要付出什么代价。",
    "The trick is a loop.":
        "诀窍是反馈环。<bookmark mark='a'/>取两个与非门，把各自的输出接到另一个的输入。此前的电路从输入流向输出；这里却反馈给自己，行为就变了。<bookmark mark='b'/>把它推向一边，它便保持在那里；推向另一边，它也会保持。输入回到空闲状态后，它记得上次被推向哪边。这种双稳态反馈是锁存器和静态存储器的基础。动态存储器稍后会用另一种机制：保存电荷，并不断刷新。",
    "Memory brings something else into the story: time, and a strange risk.":
        "存储还把时间和一种特殊风险带进了故事。<bookmark mark='a'/>锁存器像处在两个势阱之间的小球。左边是零，右边是一，小球停在其中一个低处。<bookmark mark='b'/>两者之间有一道山脊。在理想的对称模型里，小球可以永远平衡在顶上。真实锁存器则可能在不稳定的决断点附近徘徊，直到噪声和微小的不平衡使它落定。没有一个固定的稳定时间上限能覆盖所有可能的输入到达时刻。这叫作亚稳态；接收外部信号的计算机都要处理它。",
    "This is Part 5 of Computer Science, Built.":
        "这是《计算机科学，从零搭建》的第5部分。<bookmark mark='a'/>这一部分的内容：反馈，以及把锁存器看作一个动力系统，它有两个稳定状态，中间夹着一个鞍点。触发器与时钟，建立时间和保持时间，以及一个电路能承受的最快时钟。亚稳态，测量它，以及驯服它的同步器。有限状态机，以及让它们成为语言理论第一级台阶的那个定理。计数器和线性反馈移位寄存器，以及 Pebble 的寄存器堆，搭好并验证。然后是真实的存储芯片，静态的和动态的，一种翻转其中位的攻击，以及芯片出现之前用来记忆的奇特机器。",

    # ------------------------------------------------------------------ Feedback
    "Chapter one. Feedback.": "第1章。反馈。",
    "Here is the latch again, with its inputs named S bar and R bar":
        "又是这个锁存器，它的输入叫作 S 非和 R 非，分别表示置位和复位；上面的横线表示它们在为零时起作用。<bookmark mark='a'/>只要任一输入为零，与非门就输出一。所以把 S 非拉到零，Q 就变成一。于是下面那个门看到 R 非为一、Q 为一，它的输出 Q 非变成零，这个零又反馈回去，把 Q 保持在一。<bookmark mark='b'/>现在让 S 非回到一。什么都没变：仍为零的 Q 非把 Q 保持在一。锁存器记得它被置位过。<bookmark mark='c'/>把 R 非拉到零，同样的故事反向上演：Q 变成零，并在 R 非释放后保持为零。<bookmark mark='d'/>有一种输入是禁止的：两个都为零会迫使两个输出都为一，这根本不是一个存储的值；而同时释放两者，锁存器就不知道该倒向哪一边。",
    "Simulated in this series' library":
        "用本系列的库模拟，每个门用一个节拍来响应，整个故事是这样的。<bookmark mark='a'/>置位，一个节拍后 Q 升高，再过一个节拍 Q 非降低。保持，什么都不动。复位，这一对又翻回来。<bookmark mark='b'/>然后是禁止的输入：两个输出都变成一。当两个输入在同一个节拍被释放时，新的事情发生了。每个门看到对方的一，翻成零；接着每个门又看到对方的零，翻回一。在这个完全对称的模型里，它们永远互相追逐。<bookmark mark='c'/>真实的门从来不会完全匹配，所以真实的锁存器最终会落入一个状态或另一个。落入哪一个、何时落入，是下一章和第5章的主题。",
    "Two gates in a loop make a memory.":
        "两个门的环可以构成存储。三个反相器的环则不同。<bookmark mark='a'/>每个反相器都想让输出与输入相反。奇数个连成一圈，绕一周便发生矛盾，所以没有一致的二进制静态状态。在这个单位门延迟模型中，环会振荡。真实环振荡器还需要足够的增益和合适的延迟，也存在不稳定的模拟工作点。变化不断绕环传播，每个信号每隔三个门延迟翻转一次，六个门延迟后重复。<bookmark mark='b'/>芯片制造者用环形振荡器衡量工艺速度，它也能提供廉价的片上时钟；自由振荡环的时序抖动还可作为处理器真随机数的来源之一。反馈环使电路出现了新的行为。",

    # ------------------------------------------------------------------ Dynamics
    "Chapter two. Two wells and a saddle.": "第2章。两个势阱与一个鞍点。",
    "To see what really happens inside a latch":
        "要看清锁存器内部真正发生了什么，就别再用零和一来思考。<bookmark mark='a'/>它的核心是两个相互驱动的反相器，每个输出是一个电压，v1 和 v2。<bookmark mark='b'/>反相器的输出不会跳变；正如第3部分所示，它以时间常数 tau，把导线充电到传输曲线 f 所给出的值。所以这两个电压服从两个微分方程：每一个都朝着另一个的 f 值弛豫。<bookmark mark='c'/>这里的 f 是一条光滑的反相器曲线，比真实的平缓一些，好让图容易看清。锁存器现在是一个有两个变量的动力系统，我们可以一次画出它的全部行为。",
    "Every point of this square is a possible state of the latch":
        "方形中的每一点都是锁存器的一种状态：两根线各有一个电压。<bookmark mark='a'/>方程在每一点给出运动方向，用一个小箭头表示。<bookmark mark='b'/>两条曲线分别表示一个电压暂时不变的位置；它们的三个交点就是平衡点。<bookmark mark='c'/>从不同起点沿箭头走，几乎所有轨迹都会靠近两个相对的角：一个电压低、另一个高，或反过来。这就是零和一对应的两个稳定状态。<bookmark mark='d'/>中间的第三个交点是鞍点：沿对角线会靠近它，偏离对角线的不平衡则会被放大。对角线分开了两个吸引域。恰好从对角线上出发的理想模拟模型会趋向鞍点，并没有离开的原因。完全对称的模拟释放可以如此；上一章二进制模型的振荡则是另一种模型的行为。",
    "Zoom in on the saddle":
        "在鞍点附近放大，便能看清亚稳态。<bookmark mark='a'/>这里的方程近似线性，矩阵的非对角元是反相器传输曲线的斜率。<bookmark mark='b'/>以门的 RC 时间为单位，两个特征值说明了行为。沿对角线，两电压共同变化，特征值为负四，共模扰动会衰减。沿两电压之差的方向，特征值为正二，任何不平衡都会指数增长。<bookmark mark='c'/>因此微小差值 δ 按指数放大，达到有效零或一所需的时间，与一除以 δ 的对数成正比，再由增长率决定尺度。稍微偏离平衡就很快落定；越接近平衡，等待越久。当差值趋于零，时间没有统一上限。更陡的反相器增大增长率，能加快决断，却不能让它瞬时完成。",

    # ------------------------------------------------------------------ FlipFlop
    "Chapter three. Latches, flip-flops and the clock.": "第3章。锁存器、触发器与时钟。",
    "An SR latch needs two inputs and has a forbidden one.":
        "SR 锁存器需要两个输入，还存在禁止的输入组合。可以把数据及其反相信号与使能一起送入置位和复位端。<bookmark mark='a'/>输入为数据 D 和使能 E：置位请求是 D 与 E，复位请求是 D 非与 E。<bookmark mark='b'/>使能为一时，锁存器透明，Q 在几个门延迟后跟随 D；使能为零时，门关闭，保存关闭时采样的值。对于稳定的布尔输入，置位和复位请求互斥。不过真实转换存在门延迟，关闭附近的数据仍须满足建立和保持时间。这就是逐门模拟的 D 锁存器。",
    "A latch is transparent for as long as its enable is high":
        "锁存器在使能为高的整个期间都透明。如果它的输出经过逻辑又回到输入，信号就可能在门开着时绕环跑许多圈。<bookmark mark='a'/>一个办法是串联两个锁存器，由时钟的相反相位使能。时钟低时，主锁存器跟随 D，从锁存器保持；时钟上升时，主级关闭并捕获数据，从级打开，把捕获值传到 Q。<bookmark mark='b'/>理想的相反相位模型中，两级不会同时透明。真实设计必须控制相位重叠，并满足时序约束。数据在采样边沿附近保持稳定时，Q 在上升沿后取得捕获值。<bookmark mark='c'/>这就是边沿触发的 D 触发器，把连续的电路演化组织成离散的采样步骤。",
    "Put flip-flops side by side on the same clock":
        "把多个触发器并排接到同一个时钟，就得到寄存器。<bookmark mark='a'/>八个触发器组成八位寄存器，每一位在同一个上升沿采样，输出则各自经过时钟到输出延迟后稳定。<bookmark mark='b'/>同步系统的基本形状由此出现：寄存器保存状态；第3、4部分的组合逻辑根据当前状态和输入计算下一状态；每个时钟边沿，寄存器加载它。边沿之间组合输出可以有毛刺，但被寄存器采样的值必须在建立和保持窗口内稳定。异步使用的输出还需单独考虑。<bookmark mark='c'/>本系列的硬件库正是按这个图景逐周期模拟，Pebble 也建立在其中。",

    # ------------------------------------------------------------------ Timing
    "Chapter four. How fast can the clock go?": "第4章。时钟能有多快？",
    "A flip-flop makes a promise, but only if it is treated well.":
        "触发器会信守承诺，但前提是被善待。<bookmark mark='a'/>在每个上升沿周围有一个小窗口。D 必须在沿之前稳定一小段时间，即建立时间，在沿之后也要稳定一小段时间，即保持时间。在窗口之内，触发器的主锁存器正处在关闭的过程中，此时的变化恰好就是那种能把它留在鞍点上的平衡推力。<bookmark mark='b'/>触发器也不是瞬时的：新值在沿之后稍晚才出现在 Q，这就是时钟到输出延迟。这三个数字，来自每个触发器的数据手册，决定了整个处理器的速度上限。",
    "Now the clock.":
        "现在看时钟周期。<bookmark mark='a'/>两个寄存器之间有组合逻辑。上升沿发出新值，经过时钟到输出延迟，再穿过逻辑，必须在下一次捕获边沿之前至少提前一个建立时间到达。<bookmark mark='b'/>因此一个周期须容纳三项：时钟到输出延迟、最慢逻辑路径、建立时间。这个简单模型允许的最高频率是它们总和的倒数。<bookmark mark='c'/>举一个假设的预算：逻辑最坏延迟为二百九十皮秒，时钟到输出四十皮秒，建立时间三十皮秒。合计三百六十皮秒，对应约二点八吉赫。第4部分在测试的 ALU 输入上观察到二十九个门延迟，但这不能证明最坏延迟，更不是实测硅片频率。节省逻辑延迟有助于预算，第7部分还会用流水线把路径分段。",
    "One more effect, because a clock signal is a wire too.":
        "时钟信号也需要走过导线，因此还有一个影响。<bookmark mark='a'/>它到达不同寄存器的时刻不同，差值 δ 就是时钟偏斜。捕获端时钟晚到，让数据有更多时间到达，对建立条件有利。<bookmark mark='b'/>但它会让保持条件更难满足：发射端最快的路径不能太早改变捕获端仍在采样的旧值。<bookmark mark='c'/>注意保持不等式没有时钟周期。在这个模型里，增大周期只放宽建立条件，不放宽保持条件。建立检查用最大的时钟到输出和逻辑延迟，保持检查用最小值。保持失败需要改变路径或时钟关系。设计工具会在过快的短路径上增加延迟，工程师也会平衡时钟树，控制各处的到达偏差。",

    # ------------------------------------------------------------------ Meta
    "Chapter five. Metastability.": "第5章。亚稳态。",
    "Inside a single clocked circuit, designers choose the period and paths to meet setup and hold over the specified operating conditions.":
        "在单一时钟电路内，设计者选择周期和路径，使指定工作条件下的建立、保持约束得到满足。外部的按键、网络数据、传感器信号却可能随时到达。<bookmark mark='a'/>这是第3章逐门模拟的触发器，现在让 D 恰好在时钟边沿所在的那个仿真时刻变化。<bookmark mark='b'/>主锁存器在关闭过程中出现冲突，模型中的两侧振荡了几个门延迟，从级才传出一个值。这期间的二进制波形不稳定，不能作为下游可安全采样的值。真实电路通常是在鞍点附近徘徊，并非这样来回二进制振荡；共同的问题是输出延迟不再由设计者固定决定。",
    "How late? Use the dynamical system of chapter two.":
        "会晚多久？使用第2章的动力系统来观察。<bookmark mark='a'/>时钟附近的到达会留下很小的不平衡。这里均匀抽样四万个初始差值，通过示意的模拟模型积分到决断。多数很快落定，直方图却有长尾。<bookmark mark='b'/>把仍未决断的比例画在对数坐标上，尾部近似直线：超过 T 的概率按 e 的负 λT 次方衰减，λ 是鞍点的不稳定特征值。再等一个模型时间单位，尾部概率约缩小 e 的平方，即七倍。解析的鞍点模型有无界长尾；有限样本用来说明这一点，不能验证天文尺度的故障率。",
    "Engineers turn this into a single number.":
        "工程师把它转成一个指标。<bookmark mark='a'/>平均故障间隔随允许的决断时间与锁存器时间常数之比指数增长；数据变化越频繁、落入时钟边沿危险窗口的机会越多，它就越短。<bookmark mark='b'/>用一组教科书尺度的示意参数：二十皮秒的常数、一吉赫时钟、每秒一亿次的数据变化。若只给一个触发器半纳秒来稳定，模型预测平均约十小时一次失败。对要连续运行多年的芯片，这样的预测显然不能接受。",
    "The cure is cheap.":
        "降低风险的办法并不昂贵。<bookmark mark='a'/>把外部信号送过两个串联的触发器。第一级可能进入亚稳态，但只有第二级在下一次时钟边沿采样它，多给出一个周期来稳定。<bookmark mark='b'/>额外周期是增加决断时间；故障率随时间指数下降，所以用这里的示意参数，平均故障间隔变成约十的十八次方年，远大于宇宙年龄，代价多一个周期的延迟。<bookmark mark='c'/>这是同步单比特控制信号的常用结构，真实的稳定时间要由实现后的路径预算决定。脉冲和多比特数据需要合适的握手、编码或异步 FIFO；逐位独立同步不能保证一个字的一致性。Chaney 和 Molnar 在1973年测量了这种效应。忽视它，仍会造成罕见而难复现的硬件错误。",
    "It is tempting to think a better flip-flop could eliminate metastability.":
        "人们可能希望用更好的触发器消除亚稳态，但连续状态模型说明了这个愿望的限度。<bookmark mark='a'/>画出决断时间相对于数据到达时刻的曲线：远离时钟边沿，决断很快；接近临界时刻，时间越来越长，没有统一上限。<bookmark mark='b'/>Lamport 的1984年手稿、2012年发表的论文把它称为布里丹原理，名字来自夹在两堆干草之间难以选择的驴子。连续输入范围上的离散决断，不能总在统一的有限时间内完成。这里的论证假设器件状态连续依赖输入，并且要求对两类输入给出相应的稳定决断。因此，一端会选零、另一端会选一时，中间存在能让决断任意拖长的边界输入。<bookmark mark='c'/>工程师通过同步器大幅降低失效概率，而不是宣称风险完全消失。",

    # ------------------------------------------------------------------ Fsm
    "Chapter six. Finite-state machines.": "第6章。有限状态机。",
    "A register and some logic make a finite-state machine":
        "寄存器加逻辑构成有限状态机：几个比特的记忆，每个周期响应一个输入。<bookmark mark='a'/>这个机器观察比特流，最近四位是1011时便输出一。状态记录已经匹配了多少：没有匹配、1、10、101，或完整的1011。<bookmark mark='b'/>箭头表示每个输入位把状态带到哪里。错误的输入不一定清空进度：101后读到0，还保留后缀10。<bookmark mark='c'/>输出只取决于状态，称为摩尔机，名字来自 Moore 的1956年论文。Mealy 在1955年提出的米利机还让输出依赖当前输入，因此能在周期内作出响应。",
    "Feed it the input one zero one one zero one one one zero one zero one one.":
        "给它输入一零一一零一一一零一零一一。<bookmark mark='a'/>高亮的状态在图中游走，每个时钟周期一位，输出恰好升高三次，每次都紧跟在一个完整的一零一一之后，包括相互重叠的那两次。十三位的历史，而这台机器从未需要超过五个状态来记住要紧的东西。",
    "George Mealy's style puts the output on the transitions":
        "米利机把输出放在转换上，而不是状态上。<bookmark mark='a'/>每条边有输入位和输出位两个标记。检测器不再需要一个专门表示整段模式已出现的状态：处在101时读到1，就在完成模式的转换上输出一，同时回到记住单个1的状态。<bookmark mark='b'/>这里从五个状态减为四个。按图中的输出时序，组合的米利指示可以早于摩尔状态输出，但并非每一种接口都天然节省一个周期。<bookmark mark='c'/>代价是输出在周期内直接依赖输入逻辑，可能出现毛刺。设计者常把它再寄存，这又改变了延迟。两种机器可以相互转换；区别在时序和规模，而非可计算的语言。",
    "To build the machine, give each state a binary code":
        "要搭出状态机，给每个状态一个二进制编码，再用触发器存储它。<bookmark mark='a'/>编码会影响成本。普通二进制编号需要三位；相邻编号只差一位的格雷编码也需要三位。独热编码为五个状态各放一个触发器，合法状态恰有一位为一。<bookmark mark='b'/>每种编码的下一状态和输出逻辑都用未用编码作为无关项化简，再搭门并与规范比较。这次二进制最省，只用十四个门；独热多用两个触发器，逻辑却几乎同样小；这里的格雷编号最贵。<bookmark mark='c'/>没有通用赢家。触发器充足的 FPGA 常适合独热编码。跨时钟域的格雷计数器要求每次递增只变化一位，并满足相关时序约束。随意把格雷标签分给状态图，不能保证图中的每条边都只变化一位。",

    # ------------------------------------------------------------------ Nerode
    "Chapter seven. Machines and languages.": "第7章。机器与语言。",
    "A state machine that only answers yes or no at the end of its input":
        "只在输入结束时回答是或否的状态机，叫作有限自动机，它回答“是”的那些输入组成的集合，就是它的语言。<bookmark mark='a'/>这是一台识别能被三整除的二进制数的机器，从最高位开始读。它的状态是迄今读到的数模六：读入一位 b，就把数翻倍再加 b。余数为零或三时接受。<bookmark mark='b'/>它能用，但很浪费。六个状态是这个语言的机器所能有的最少数目吗？1958年的一条定理精确地回答了这个问题，而且对所有语言一次回答。",
    "John Myhill and Anil Nerode looked at a language from the outside":
        "Myhill 和 Nerode 从语言本身出发，不先指定机器。<bookmark mark='a'/>如果任何后缀都不能区分两个前缀，就称它们等价：对所有 z，xz 属于语言当且仅当 yz 属于语言。<bookmark mark='b'/>定理说，语言能由有限自动机识别，当且仅当这个等价关系只有有限多个类；最小自动机恰好每个类一个状态。<bookmark mark='c'/>证明很短。不等价的前缀必须到达不同状态，否则所有后缀都会受到相同对待，因此状态数至少是类数。反过来，类本身就构成机器：读一个比特，把 x 的类送到追加该比特后的类。这个操作定义良好，因为等价前缀追加同一位后仍然等价。<bookmark mark='d'/>对三的倍数，前缀等价恰好意味着模三余数相同。只有三个类，所以三个状态足够，原来的六状态机器多了三个。",
    "There is an algorithm that finds those classes in any machine.":
        "有算法可以找出机器里的这些类。<bookmark mark='a'/>先把状态分成接受和拒绝两块；空后缀已经能区分它们。<bookmark mark='b'/>再逐块检查每个输入位把各状态带到哪一块。去向不同就要拆开，因为存在能区分它们的后缀。这里1与4相似，2与5相似，但两组的去向不同，拒绝块便分成两块。<bookmark mark='c'/>反复进行，直到不再分裂，剩下0与3、1与4、2与5，正是模三的余数类。<bookmark mark='d'/>把每块合成一个状态，就得到最小机器。这里用的是简单的 Moore 分割法；Hopcroft 的1971年算法对固定字母表达到 n log n 时间。这类算法用于词法分析器和正则语言工具；并非每个正则表达式引擎都使用最小确定自动机。",
    "This is the first rung of a ladder that the series climbs in Part 12.":
        "这是第12部分要攀登的第一层。<bookmark mark='a'/>固定内存的有限自动机识别正则语言，即经典正则表达式和有限状态词法分析器描述的模式。一些实用正则引擎的反向引用等扩展已经超出正则语言。加上栈，就得到处理上下文无关结构的机器；加上无界纸带，便回到第1部分能完成所有可计算任务的图灵机。<bookmark mark='b'/>Myhill–Nerode 也指出第一道边界：先若干个0，再相同个数的1，有无限多个等价类。前缀0的 i 次方与0的 j 次方，可以被后缀1的 i 次方区分。因此再聪明的有限自动机也不能识别它。",

    # ------------------------------------------------------------------ Lfsr
    "Chapter eight. Counters and shift registers.": "第8章。计数器与移位寄存器。",
    "With registers and a clock, some useful circuits need almost no logic.":
        "有了寄存器和时钟，有些有用的电路几乎不需要逻辑。<bookmark mark='a'/>计数器是一个下一个值等于自身加一的寄存器：把第4部分的加法器反馈回来。它走遍每一个数再绕回去，处理器就是靠它记住自己在程序中的位置。<bookmark mark='b'/>移位寄存器根本不需要逻辑：每个触发器在每个时钟沿取它邻居的值，于是整个模式每个周期滑动一位。每一条串行链路，USB、PCI Express、以太网，都用移位寄存器把并行的字变成比特流，再变回来。只要做一个小改动，移位寄存器就会变成非同寻常的东西。",
    "Take a four-bit shift register":
        "拿一个四位移位寄存器，不再从外部喂它，而是喂给它自己两位的异或。<bookmark mark='a'/>每个时钟周期，各位向前移动，新的一位是最后两位的异或。从一零零零开始，观察这些状态。<bookmark mark='b'/>它走过十五种不同的模式，每一种非零的四位模式恰好一次，顺序看起来是打乱的，然后回到起点。只有全零状态不在其中，因为它会永远保持为零。<bookmark mark='c'/>这就是线性反馈移位寄存器，抽头的选择对应于多项式 x 的四次方加 x 的三次方加一。抽头选错了，循环就会更短。",
    "The explanation is algebra over the field with two elements":
        "原因是二元域上的代数：一加一等于零，加法就是异或。<bookmark mark='a'/>把寄存器的位看作多项式的系数；用同一反馈多项式的伽罗瓦接线最清楚，它把异或分散在移位中。<bookmark mark='b'/>一个时钟步把多项式乘以 x，再对反馈多项式取模，就像整数取模。多项式不可约时，这个商结构才是一个域；可约时则不一定。<bookmark mark='c'/>从一出发，所经状态是 x 的各次幂，周期是最小的回到一的幂次；对应的两种接线具有相同周期。<bookmark mark='d'/>周期达到二的 n 次方减一，当且仅当多项式是本原的，也就是 x 的幂遍历这个有限域的所有非零元素。Golomb 在二十世纪五十年代研究了这套理论，此后这些寄存器用于编码、密码和测试。",
    "Here are all monic feedback polynomials of degrees two through eight with constant coefficient one, so the shift is invertible, each simulated from a nonzero seed until it repeats.":
        "这里枚举二到八次、最高项系数和常数项都为一的反馈多项式。常数项为一使移位可逆；每个都从非零种子模拟到重复。<bookmark mark='a'/>八次共有一百二十八个，其中十六个达到二百五十五的最大周期。每一行都符合域论公式：二的 n 次方减一的欧拉函数值，再除以 n。<bookmark mark='b'/>这些电路用途广泛。磁盘和网络的 CRC 用这样的多项式除法，第28部分会讲。流密码也曾使用它们，第29部分会说明为什么单纯线性结构容易被预测。串行链路用它们扰码，GPS 用相关的码序列区分卫星，芯片也用它们产生自测试图样。",

    # ------------------------------------------------------------------ RegFile
    "Chapter nine. Pebble's register file.": "第9章。Pebble 的寄存器堆。",
    "Pebble's instructions name three registers at once":
        "Pebble 的指令一次要指明三个寄存器：add r3、r1、r2 读两个寄存器、写第三个。所以它的寄存器堆有两个读端口和一个写端口。<bookmark mark='a'/>十六个寄存器，每个三十二个触发器，只有寄存器零例外，指令集规定它恒为零，所以根本不需要触发器。<bookmark mark='b'/>写入时，第3部分的译码器把四位写地址变成每个寄存器一根使能线；在时钟沿，被使能的寄存器载入写数据，其余每个寄存器通过每一位上的多路选择器，把自己的值重新载入。<bookmark mark='c'/>读出时，两棵三十二位宽的多路选择器树，在同一个周期里挑出读地址指明的两个寄存器。",
    "One subtlety matters as soon as the processor gets faster.":
        "一旦处理器变快，有一个细节就变得要紧。<bookmark mark='a'/>第一条指令写寄存器三，下一条读它。寄存器堆在时钟沿写入、在周期中读出，所以只要第二条指令在下一个周期读，新值就已经在触发器里了。<bookmark mark='b'/>但在第7部分的流水线处理器里，一条指令可能恰好在另一条写寄存器三的同一个周期读它。设计上的解决办法，要么在周期的前半写、后半读，要么用旁路：一个比较器发现读地址等于写地址，一个多路选择器就把新值直接送到输出。这些转发通路，以及它们不够用的时候，是第7部分的一大块内容。",
    "In the series' library this register file is a checked circuit model.":
        "本系列库中的寄存器堆是一个经过验证的电路模型。这里统计选定门基中的逻辑门，而不是估计晶体管面积。<bookmark mark='a'/>四百八十个触发器，周围不到六千个门负责译码和多路选择。二百五十六个副本各运行六十四个周期的随机读写，每个读值都与保存十六个变量的 Python 模型一致。<bookmark mark='b'/>再看门花在哪里。每多一个读端口，就多一棵三十二位宽的多路选择树，约两千个门；每多一个写端口，就需要更多译码与更宽的选择逻辑。每周期执行多条指令的处理器需要许多端口，寄存器堆因而会成为面积和功耗的重要来源，第7、8部分会继续。",

    # ------------------------------------------------------------------ Sram
    "Chapter ten. Static memory.": "第10章。静态存储器。",
    "A register file of flip-flops is fast but large.":
        "用触发器搭寄存器堆，速度快但面积大。百万位规模的阵列常用图中的紧凑六晶体管单元。<bookmark mark='a'/>核心还是第2章的两个交叉耦合反相器，四个晶体管，形成两个稳定状态。<bookmark mark='b'/>再加两个由字线控制的晶体管，把两侧接到一对位线，总共六个晶体管。在供电并满足工作裕量时，它能保持存储值。<bookmark mark='c'/>读出时先把两根位线充电，接通单元后，其中一侧被略微拉低。读出放大器利用再生反馈，把小差值放大成逻辑电平。写入时则由更强的位线驱动器改变单元的状态。",
    "An idealized regenerative sense amplifier reuses chapter two's instability.":
        "理想化的再生读出放大器利用第2章的不稳定性。<bookmark mark='a'/>它也是一个锁存器，但会先把内部两节点置于不稳定工作点附近的平衡状态。真实电路选择合适的偏置和共模电压；图中的归一化相图只说明再生原理。<bookmark mark='b'/>单元先把两根位线拉开很小的差值，再把这个差值送进放大器。<bookmark mark='c'/>释放之后，原本带来亚稳态风险的不稳定性反而有用：差值指数增长，迅速形成完整的零或一。差值越小，放大所需时间越长。这也是存储器设计者要规定放大器能在时限内可靠读出的最小信号的原因。",
    "Memories put their cells in a grid.":
        "存储单元排成网格。<bookmark mark='a'/>地址分成两部分，高位经过行译码器拉高一根字线，把该行单元接到各自位线。<bookmark mark='b'/>读出放大器感测各列，再由列多路选择器选出需要的数据。<bookmark mark='c'/>许多处理器缓存采用这样的 SRAM 阵列，也有使用其他存储技术的缓存。第9部分会组织它们。一些大型服务器处理器拥有数百兆字节缓存，对应数十亿个单元，却仍然嫌少。六晶体管单元还要加上布线，所以缓存可能占据很大芯片面积；更大容量的主存需要更高的密度。",

    # ------------------------------------------------------------------ Dram
    "Chapter eleven. Dynamic memory.": "第11章。动态存储器。",
    "In 1966 Robert Dennard at IBM found a much smaller way to store a bit.":
        "1966年，IBM 的 Robert Dennard 想到更紧凑的存储方式。<bookmark mark='a'/>一个作为开关的晶体管，加一个电容；用电容上的电荷表示比特，在这个示意中充电是一，低电荷是零。<bookmark mark='b'/>读出时拉高字线，把小电容连到大得多的位线，电荷重新分配，只引起很小的电压变化，由读出放大器检测。<bookmark mark='c'/>读出扰动了单元的存储电平，所以放大器要立即恢复它。这就是动态存储器。Intel 的1103在1970年取得商业成功，用的是早期三晶体管单元。一个晶体管加一个电容的结构后来才成为高密度 DRAM 的主流，半导体存储器也逐渐取代磁芯。",
    "There is a second problem.":
        "还有第二个问题。<bookmark mark='a'/>电容会漏电。最弱的单元里，电荷不到一秒就流走了，一个一会悄悄变成零。<bookmark mark='b'/>所以内存不停地给自己补电。芯片一行一行地读出里面的内容，再满格写回去，大约六十四毫秒就轮完所有的行，天热时还要更快。就像转盘子的杂技演员，在一根根棍子之间来回跑。这就是它叫“动态”的原因：这些位能活下来，只因为一直有人在重写它们。而这要花时间，也要花能量，哪怕你的电脑什么都没在做。",
    "DRAM trades a much smaller cell for additional control complexity.":
        "这种交换让 DRAM 适合做主存：用更小的单元换取控制复杂性。图中的面积示例约缩小二十倍，实际比例依工艺而变。<bookmark mark='a'/>小型 SRAM 阵列可以在纳秒尺度响应，打开 DRAM 行通常需几十纳秒，具体取决于阵列和技术。<bookmark mark='b'/>一次行激活把一整行数千位送到读出放大器组成的行缓冲。读取选择的列时，放大器也在恢复单元；预充电再为访问其他行准备位线。继续访问已经打开的行较快，换行则需要更多步骤。芯片分成多个存储体，控制器重排请求来利用行命中。DDR4常用八次传输的突发，DDR5默认十六次，以分摊命令和阵列开销。第9部分会搭建缓存层次。",

    # ------------------------------------------------------------------ Rowhammer
    "Chapter twelve. When memory leaks.": "第12章。当存储器泄漏时。",
    "As DRAM cells shrank, their neighbours came uncomfortably close.":
        "随着 DRAM 单元缩小，它们的邻居近得让人不安。2014年，卡内基梅隆大学和英特尔的金允勋、奥努尔·穆特卢及其同事发表了一项令人不安的测量。<bookmark mark='a'/>选两行内存，尽可能快地交替访问它们：打开一行，打开另一行，一遍又一遍。每打开一行，电活动就会扰动它旁边的行，让那些单元漏掉一点电荷。<bookmark mark='b'/>在两次刷新之间这样做足够多次，夹在中间的那一行，受害行，程序从未碰过它，其中最弱的单元就会失去足够的电荷而翻转。<bookmark mark='c'/>他们测试的一百二十九条 DDR3 内存条中，有一百一十条出现了位翻转，有的只需十三万九千次激活，远在一个六十四毫秒的刷新周期之内。",
    "Why did this appear only around 2010?":
        "为什么直到二〇一〇年前后才出现？<bookmark mark='a'/>因为单元变小了，也挨得更近了。现在一个单元里只有几万个电子，甚至更少。<bookmark mark='b'/>每次打开一行，它的字线就从零跳到满电压。隔壁的行感觉得到这一跳，每次都漏得快一点。<bookmark mark='c'/>六十四毫秒的刷新间隔，是为普通的漏电选的，还留了些余量。没有人想过，邻居会把门摔上十万次。为可靠性留的余量，悄悄变成了挡住攻击者的墙，而没有人在看守它。",
    "At first it looked like a reliability problem. It is a security problem.":
        "它起初像可靠性问题，却也会破坏安全。<bookmark mark='a'/>2015年，Google Project Zero 的 Seaborn 与 Dullien 利用页表中的翻转破坏了进程隔离。第32部分会讲页表。<bookmark mark='b'/>后续研究也展示了来自网页脚本和 Android 应用的场景。<bookmark mark='c'/>防御包括更频繁的刷新、激活跟踪、提前刷新潜在受害行和纠错码。<bookmark mark='d'/>每种措施都要说明适用范围。TRRespass 在2020年绕过了若干已部署的 DDR4 跟踪机制；这不等于每一种刷新策略、计数器设计或纠错码都失效。<bookmark mark='e'/>更深的教训贯穿全系列：每一层都提供简化承诺，存储器承诺保留写入的数据；行锤说明底层物理会突破这个抽象，第42部分还会遇到相关问题。",

    # ------------------------------------------------------------------ Logic
    "Chapter thirteen. Clocks, and memory as logic.": "第13章。时钟，以及作为逻辑的存储器。",
    "Within a simple synchronous clock domain, the design discipline is a few strict rules.":
        "在一个简单的同步时钟域里，设计遵循几条纪律。<bookmark mark='a'/>触发器共享这个域的时钟，反馈环经过寄存器，路径满足建立和保持条件；来自无关时钟域的信号采用合适的同步协议。<bookmark mark='b'/>在这些假设下，电路就能按有限状态机的图景，每个时钟一步，像本系列逐周期模拟 Pebble 那样。可预测性很有价值。<bookmark mark='c'/>代价是周期受最慢路径约束，时钟网络也可能占动态功耗的很大一部分，具体比例依芯片而变。时钟门控可以停止闲置模块的时钟，现代芯片还分成多个时钟域，在边界使用同步机制。",
    "There is another way: circuits with no clock at all":
        "也有完全不靠全局时钟的办法：电路在完成工作时互相发信号。<bookmark mark='a'/>Muller 在二十世纪五十年代提出的 C 元件是基本构件之一。两个输入都为一，输出变一；都为零，输出变零；输入不一致时，保存原来的值。它本身就是需要反馈的小状态机。<bookmark mark='b'/>它等到两个输入一致，适合组织握手。这样的异步电路按本次工作的完成情况前进，闲置时不必发生时钟驱动的翻转，但泄漏等静态功耗仍在。设计和验证较复杂，因此常见于特定低功耗电路、仲裁器和时钟域边界等场景。",
    "Memory and logic are closer than they look.":
        "存储器和逻辑比看起来更接近。<bookmark mark='a'/>只读存储器接受一个地址，返回一个存储的字。把一张真值表存进去，用输入作地址，它就计算这个函数：这里是三位的多数和奇偶。<bookmark mark='b'/>可编程逻辑阵列用一个可编程的与门平面接一个或门平面做同样的事，把第3部分的范式铺在硅片上。FPGA 把第3部分的查找表与触发器配对，所以也能容纳状态机。因为 FPGA 一秒钟就能重新接线，芯片设计者在下一代处理器制造出来之前很久，就让它在成排的 FPGA 上运行，数据中心也用它们来做网卡和搜索引擎，这些逻辑每隔几个月就要改一次。<bookmark mark='c'/>许多处理器保存一个控制字的只读存储器，用指令和指令内的步骤来索引，产生操控数据通路的信号。这就是微码，第6部分会用同样的方式，或者用普通的逻辑，来搭建 Pebble 的控制器，并比较两者。",

    # ------------------------------------------------------------------ History
    "Chapter fourteen. Remembering, before chips.": "第14章。芯片之前的记忆。",
    "Before chips, computers remembered in ways that sound like science fiction.":
        "在芯片出现之前，计算机的记忆方式听起来像科幻小说。<bookmark mark='a'/>延迟线把位变成声脉冲，沿着装满水银的管子传播；一位只在它的脉冲到达末端的那一刻可用，所以程序员要围绕时序来安排数据。莫里斯·威尔克斯1949年在剑桥的 EDSAC 就用它们。<bookmark mark='b'/>威廉姆斯管把位存成阴极射线管屏幕上的电荷斑点，必须不断重画，就像 DRAM 的刷新；第一台存储程序计算机曼彻斯特宝贝机在1948年就靠它运行，有三十二个字的存储。<bookmark mark='c'/>然后是磁芯存储器，磁化的小环，它统治了二十年，直到1970年的英特尔1103把一千位放进一块芯片，摩尔定律的曲线接管了一切。<bookmark mark='d'/>断电也能保存电荷的闪存，在20世纪80年代出现；它是第34部分的存储。",
    "The delay line deserves a closer look too":
        "延迟线也值得细看，因为它让程序员以一种至今仍在沿用的方式思考存储器。<bookmark mark='a'/>一根约一米半长的水银管，两端各有一块石英晶体。一块晶体把电脉冲变成声音；声音沿着水银缓缓爬行；另一块晶体把它变回脉冲，经过放大、整形，再送回去。只要机器在运行，这些位就一直循环。<bookmark mark='b'/>但一个字只有在经过管子末端的那一刻才能读出。所以程序员把每条指令和每块数据放在恰好在上一步完成时到达的位置，这门手艺叫作最优编程。<bookmark mark='c'/>这是第9部分围绕它搭建整个层次结构的那个教训的第一个例子：你的数据在哪里、何时到达，决定了程序跑多快。",
    "Core memory deserves a closer look":
        "磁芯存储器值得细看，它的若干想法仍与今天相通。<bookmark mark='a'/>每位是一个小铁氧体环，沿两种方向之一磁化，穿在导线网格里。<bookmark mark='b'/>选中一个磁芯时，行线和列线各提供翻转所需电流的一半，只有交点得到足够电流。这是利用磁化阈值直接实现二维选择。<bookmark mark='c'/>读出时试着把它翻到零，检测是否产生脉冲，因此会破坏旧值，需要恢复，类似 DRAM 的读后恢复。<bookmark mark='d'/>但磁芯断电后仍能保留磁化状态。许多阵列要费力地手工装配；Apollo 制导计算机的固定程序则使用相关的磁芯绳存储器，以导线穿绕方式编码。",

    # ------------------------------------------------------------------ Frontier
    "Chapter fifteen. Frontier: defending memory.": "第15章。前沿：保护存储器。",
    "Chapter twelve met Rowhammer":
        "第12章见过行锤：反复激活一行会扰动邻近单元。研究持续追踪这种风险。<bookmark mark='a'/>2014年报告过十三万九千次的例子。2020年的研究测试了超过一千五百颗芯片，关闭防护后，新 DDR4 器件的部分阈值在一万次附近，最脆弱样本的双边测试中每个攻击行约四千八百次，总计约九千六百次。<bookmark mark='b'/>更小的单元和更近的距离，使许多被测器件更脆弱；这是一组测量趋势，不是每代每款都必然更弱的定律。<bookmark mark='c'/>在六十四毫秒窗口里，按行周期时间计算，单存储体的理想预算约一百四十万次激活，暂时忽略刷新和防护开销。<bookmark mark='d'/>它远高于这里的某些实验阈值。不过真实安全分析还要说明测试条件、攻击行贡献和物理受害范围。",
    "The simplest defence, proposed with the discovery, is a coin toss.":
        "一种简单的防御思路是掷硬币。<bookmark mark='a'/>在这里的简化变体里，每次激活都以独立概率 p 刷新模型中的全部受害邻行。原始 PARA 会选择一个相邻行，还要把选中相应受害行的概率算进去。<bookmark mark='b'/>若需要连续 T 次激活而没有刷新，单段漏过的概率是一减 p 的 T 次方，约为 e 的负 pT 次方。<bookmark mark='c'/>为给模型中每个存储体建立保守的百分之一年度上界，要计入每一个可能结束这种连续段的激活位置，最多是全年秒数除以行周期。把位置总数乘单段概率，就是联合上界；连续段可以重叠，无须假定这些段互相独立。<bookmark mark='d'/>阈值十三万九千时，p 约百分之零点零三；一万时约百分之零点四；一千时接近百分之四。每次成功的硬币都刷新模型规定的邻行。这个计算只在明确的事件和时序模型中成立，说明存储状态与刷新开销的交换，而不是对任意物理扰动的证书。",
    "The other way is to count.":
        "另一条路是计数。给每一行放精确计数器，成本很高。但这也像第20部分的流式频繁项问题，Misra 与 Gries 在1982年给出了节省空间的方法。<bookmark mark='a'/>保存 k 个正计数器。已跟踪的行加一；新行若有空位，放入计数一；若满了，所有计数减一并删掉零项。模型中刷新受害邻行后，也要移除对应攻击行的计数器，不能留下会减成负数的占位零。<bookmark mark='b'/>一次全表递减抵消 k 加一个事件，因此 W 次激活中最多有 W 除以 k 加一次递减，任一行的估计少算量也不超过它。<bookmark mark='c'/>估计达到 T 的一半就立即刷新。在这个有限窗口、立即刷新模型里，k 至少为二 W 除以 T 是充分选择，并不是最少计数器定理。<bookmark mark='d'/>用这里的参数，十三万九千对应二十个计数器，一万对应二百七十七，一千对应近三千。Park 等人的 Graphene 在2020年也利用频繁项计数，但采用溢出计数表，并考虑刷新窗口错位及多个攻击行的贡献。这里的玩具跟踪器并不等于它完整的物理安全保证。",
    "What happens with too few counters?":
        "计数器太少会怎样？<bookmark mark='a'/>我们来当攻击者。轮流敲打二十行，混进一些普通的访问，再试试不同大小的追踪器。<bookmark mark='b'/>只有四个或十六个计数器时，这二十行不停地把彼此挤出表格。什么都没有被刷新，每一行都被打开了六万次，是危险线的六倍。<bookmark mark='c'/>同时敲打很多行，正是 TRRespass 的思路，二〇二〇年它攻破了真实内存芯片里的追踪器。我们的只是玩具，厂家的设计是保密的。<bookmark mark='d'/>六十四个计数器扛住了这次攻击，但那是运气。我们的界说，在这个模型里，二百七十七个永远够用。运气不是保证，证明才是。",
    "Where the research stands.":
        "研究现在走到哪里。<bookmark mark='a'/>2021年的 Half-Double 和2023年的 RowPress 表明，物理模型很重要：扰动可以影响更远的行，较长的行开启时间也会减少引发翻转所需的激活次数。<bookmark mark='b'/>PRAC 是2024年加入 DDR5 规范的框架，结合逐行激活计数和控制器退避。安全仍取决于计数、复位、排队及刷新设计；支持规范不代表每个实际部署都已获得保证。<bookmark mark='c'/>2024年的 CoMeT 使用 count-min sketch，在规定的更新与复位规则下可以多算，却不会少算。哈希碰撞可能增加刷新开销；这里的随机性不能简单描述成用安全换空间。<bookmark mark='d'/>截至2026年11月，一个具体研究任务是：依据明确的扰动和时序模型验证完整实现。2026年6月的 AutoPRAC 预印本报告，用模型检查发现了一种 PRAC 提案的计数器复位缺陷。这里核对归属，并未独立证明该论文。挑战是在面积、延迟、能量和刷新成本可承受时，给出可靠且适用范围清楚的保证。",
    # ------------------------------------------------------------------ Outro
    "What we built in this part.":
        "这一部分我们搭建了反馈和保存一位的 SR 锁存器，也把锁存器看成两个势阱和一个鞍点的动力系统。理想化的亚稳态未决断概率有指数长尾，没有覆盖全部输入的固定稳定时间上限。还有触发器、时钟、建立和保持时间、同步器；有限状态机与给出最小机器的 Myhill–Nerode 定理；本原反馈、从非零种子启动并遍历非零状态的 LFSR、Pebble 的寄存器堆，以及需要不断恢复电荷才能保存数据的动态存储器。",
    "Where this comes back.":
        "这些会在哪里再出现。寄存器、时钟和寄存器堆在第6部分变成 Pebble，第7部分用更多的寄存器切开它的关键路径。静态和动态存储器是第9部分存储层次结构的原材料。有限自动机是第12部分语言、以及第25部分极限的第一级台阶。二元域上的移位寄存器在第28部分以检错码的形式回来，在第29部分以密码的形式回来。行锤攻击会在虚拟内存和网络安全中回来，而决定哪个请求先到的仲裁器，会在许多处理器、乃至许多机器必须达成一致时回来。",
    "In practice: unrelated clock-domain crossings need appropriate synchronizers, handshakes or asynchronous FIFOs, with dedicated checks.":
        "实际工作中，无关时钟域的跨越需要合适的同步器、握手或异步 FIFO，并配合专门检查。服务器使用纠错存储器处理其码能力范围内的错误，并在后台擦洗。嵌入式固件常由状态机组织，协议、解析和正则工具也常含有限状态部分；完整的解析器和协议实现则可能需要更多内存。",
    "Seven problems, with full solutions in the part's notes.":
        "七道习题，完整解答在本部分的笔记中，可以随时暂停。第六道请你亲自使用时序电路库。最后一道带星号，要求在有界模型中证明计数保证，复现并修复计数器复位的回归例子，再思考真实物理防御必须明确哪些假设。",
    "Next time: the stored-program computer, the end of act one.":
        "下一次：存储程序计算机，第一幕的终点。我们已经有了门、加法器、算术逻辑单元、寄存器和存储器。第6部分把它们组装在一起，加上程序计数器、指令译码器和控制单元，就成了 Pebble 本身：一台由与非门搭成的三十二位处理器，它从存储器中取出自己的指令并执行，包括第1部分的欧几里得程序。",
    "The books and papers this part follows are on screen":
        "这一部分依据的书和论文都在屏幕上，也在笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
