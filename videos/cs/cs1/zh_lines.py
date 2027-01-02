"""Chinese narration for cs1: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第1部分：什么是计算？"

CHAPTERS = {
    "Hook": "石子",
    "Algorithms": "1. 机器出现之前的算法",
    "Engines": "2. 计算引擎",
    "Hilbert": "3. 希尔伯特的问题",
    "Machine": "4. 图灵机",
    "Programming": "5. 用一张表编程",
    "Robust": "6. 更多纸带，同样的能力",
    "Universal": "7. 通用机",
    "Models": "8. 别的机器，同样的能力",
    "Thesis": "9. 丘奇–图灵论题",
    "Diagonal": "10. 问题比程序多",
    "Halting": "11. 停机问题",
    "Reductions": "12. 归约",
    "Beavers": "13. 忙碌海狸",
    "Frontier": "14. 前沿：可知的边缘",
    "Series": "15. 我们将要搭建什么",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "And one task will travel with us through every layer. We call it the Job: count the words in thirty novels, and list the twenty most common.":
        "还有一个任务会陪我们走过每一层。我们就叫它“任务”：数一数三十部小说里的词，列出最常见的二十个。<bookmark mark='a'/>每当某一部分让它更快或更便宜，这本账就多一行。先是 Pebble，一个门一个门地来。然后是流水线、缓存、更多核心、编译器、更好的算法，最后是一个集群和一张云账单。<bookmark mark='b'/>这本账会用数据回答一个问题：更好的硬件，和更好的想法，哪个更要紧？",
    # ------------------------------------------------------------------ the opening
    "Zoom in on the first twelve hundred steps, and you can see the machine at work. A head sweeps back and forth across a growing block of ones, in a pattern that almost repeats, and never quite does. It goes on like that for forty-seven million steps, and then it stops. That's what made the proof so hard.":
        "放大最初的一千二百步，你就能看见机器在干活。读写头在一块越来越大的一上来回扫动，图案几乎重复，却从不完全重复。它就这样走了四千七百万步，然后停了。证明之所以这么难，原因就在这里。",
    # ------------------------------------------------------------------ the opening
    "That left the third wish, the decision problem, and there was a reason it was hard.":
        "剩下第三个愿望，判定问题，而它之所以难是有原因的。<bookmark mark='a'/>要证明一个程序存在，你把它写出来，检查它管用就行。<bookmark mark='b'/>要证明没有这样的程序，你得先说清楚什么才算程序，再把它们全部排除。没有人说清过。<bookmark mark='c'/>1936年，前后不过几周，有两个人说清了。在普林斯顿，阿隆佐·丘奇用的是函数的演算。在剑桥，艾伦·图灵用的是一台机器。两人都回答希尔伯特：不行。我们从图灵的开始，因为它造得出来。",
    # ------------------------------------------------------------------ the opening
    "You'll meet all of this again. The universal machine becomes the computer we build in Part 6. Things that never change, and things that can only shrink, become the proofs of Part 2. The table of states becomes the finite automaton, and the lambda calculus the theory of types. The diagonal trick and the green paint run through Parts 25 to 27. And the question of speed becomes the theory of complexity.":
        "这一切你都会再遇到。通用机器会变成我们在第6部分造的计算机。不变的量和只能变小的量，会变成第2部分的证明。状态表会变成有限自动机，λ演算会变成类型理论。对角线的窍门和那罐绿漆，贯穿第25到27部分。而关于速度的问题，会变成复杂性理论。",
    # ------------------------------------------------------------------ the opening
    "You tap a photo, and it opens.":
        "你点一下照片，它就打开了。<bookmark mark='a'/>这一点的下面是一个应用，应用下面是一门语言。语言下面是芯片，芯片由开关组成。<bookmark mark='b'/>在这栋楼某一层工作的人，大多没见过别的楼层。<bookmark mark='c'/>我们要从最底下开始走完整座楼梯，一边走，一边把每一层造出来。",
    # ------------------------------------------------------------------ the opening
    "There's a mouse in your house, and you want to be sure it can never get out.":
        "你家里有只老鼠，你想确定它永远跑不出去。<bookmark mark='a'/>你可以盯着它一辈子。<bookmark mark='b'/>也可以绕屋子走一圈，检查每个房间的每个洞都只通向另一个房间。<bookmark mark='c'/>不必永远等下去，也能证明一件事永远不会停，就是靠这个办法。而对某些机器，至今没有人找到那几面墙。",
    # ------------------------------------------------------------------ the opening
    "Here's a competition. Write a program on the back of a postcard. The one that runs longest wins.":
        "来一场比赛。在明信片背面写一个程序，运行得最久的获胜。<bookmark mark='a'/>有个条件：它最后必须停下来。永远运行的程序取消资格。<bookmark mark='b'/>一张明信片上能写下的东西只有那么多种，所以一定有一个冠军。<bookmark mark='c'/>可是想想裁判吧，他盯着一个已经跑了一年的程序。这是冠军，还是作弊？",
    # ------------------------------------------------------------------ the opening
    "Suppose you know for certain that no key in the world opens every door.":
        "假设你确切知道，世上没有一把钥匙能打开所有的门。<bookmark mark='a'/>这时推销员向你推荐一把能打开所有绿门的钥匙。听起来要谦虚些。<bookmark mark='b'/>可你有一罐绿漆。<bookmark mark='c'/>有了他的钥匙和你的油漆，你就能打开任何一扇门。所以他的钥匙也不可能存在。你连看都没看，就证明了这一点。",
    # ------------------------------------------------------------------ the opening
    "The little wheel on your screen is turning. Has the program frozen, or will it be done in a minute?":
        "屏幕上的小圆圈一直在转。程序是卡死了，还是再过一分钟就好？<bookmark mark='a'/>你等着。再等等。<bookmark mark='b'/>最后你把它关了，而你永远不会知道，它是不是只差一秒就完成了。<bookmark mark='c'/>总该有哪个聪明人能写一个程序，看一眼你的程序，直接告诉你答案吧。",
    # ------------------------------------------------------------------ the opening
    "A full theatre. Are there more people, or more seats?":
        "剧院坐满了。是人多，还是座位多？<bookmark mark='a'/>你不用数。如果人人都坐着，又没有空座位，那数目就一样。<bookmark mark='b'/>哪怕数不过来，哪怕剧院没有尽头，配对这个办法照样管用。<bookmark mark='c'/>那我们来问问：让每个可能的程序都坐到一个待解的问题旁边，最后会有谁没有座位？",
    # ------------------------------------------------------------------ the opening
    "Hot and cold are feelings. A thermometer gives you a number.":
        "冷和热是感觉。温度计给你一个数字。<bookmark mark='a'/>你能证明这个数字量的就是那种感觉吗？不能，因为感觉不是数学。<bookmark mark='b'/>你能做的是检查。每次天热，数字就高，几百年下来，你就不再担心了。<bookmark mark='c'/>图灵的机器，就是“可计算”这个词的温度计。我们该不该信它？",
    # ------------------------------------------------------------------ the opening
    "Three sailors who have never met each draw a map of an island.":
        "三个从没见过面的水手，各自画了一张海岛的地图。<bookmark mark='a'/>一个从北边来，一个从南边来，还有一个是夜里漂过来的。<bookmark mark='b'/>把三张地图并排一放，海岸线一模一样。这下你相当确信，这座岛是真的。<bookmark mark='c'/>计算也发生过类似的事。一个探险者从函数出发，一个从石子出发，还有一个从一排彩色方格出发。",
    # ------------------------------------------------------------------ the opening
    "A music box plays one tune, the one its pins were cut for.":
        "音乐盒只会奏一支曲子，就是它的针脚刻好的那一支。想听别的，就得再买一个盒子。<bookmark mark='a'/>唱机不一样。换一张唱片，同一台机器就放出新的东西。<bookmark mark='b'/>曲子变成了可以携带、复制、寄给朋友的东西。<bookmark mark='c'/>1936年，每一台计算机器都是音乐盒。图灵想出了怎样造唱机。",
    # ------------------------------------------------------------------ the opening
    "You cook dinner on a single hot plate, one pan after another, and it takes all evening.":
        "你用一个小电炉做晚饭，一锅接一锅，要忙一整晚。<bookmark mark='a'/>后来你搬进一间有四个灶眼的厨房。半小时饭就上桌了。<bookmark mark='b'/>可那还是同一顿饭。<bookmark mark='c'/>那么对我们的机器也可以这样问。给它更多装备，它只是变快，还是能做出以前根本做不出的东西？",
    # ------------------------------------------------------------------ the opening
    "The word racecar reads the same backwards. You saw that at a glance.":
        "racecar 这个词倒过来读也一样。你一眼就看出来了。<bookmark mark='a'/>现在透过钥匙孔看它，一次只看一个字母。<bookmark mark='b'/>你得走到一头，把那个字母记在心里，再一路走到另一头去比较。<bookmark mark='c'/>我们的机器永远只能透过钥匙孔看。那该怎么告诉它做什么呢？",
    # ------------------------------------------------------------------ the opening
    "If you had met a computer in 1936, it would have been a person. Computing was a job.":
        "如果你在1936年遇到一个 computer，那会是一个人。计算是一份工作。<bookmark mark='a'/>你坐在桌前，有铅笔、方格纸和一张说明，整天做算术。<bookmark mark='b'/>现在，把这份工作用不着的东西都拿走。桌子可以不要，椅子也可以，聪明也可以。<bookmark mark='c'/>最少能剩下什么，而它仍然会计算？",
    # ------------------------------------------------------------------ the opening
    "Two people are arguing, and each is sure the other is wrong.":
        "两个人在争论，都认定对方错了。<bookmark mark='a'/>十七世纪，戈特弗里德·莱布尼茨梦想过一种更好的办法：把双方的话都用精确的符号写下来。<bookmark mark='b'/>这样谁也不用嚷嚷。他们可以拿起笔说：我们来算一算吧。<bookmark mark='c'/>两百多年后，当时最有名的数学家之一想为整个数学做到这件事。",
    # ------------------------------------------------------------------ the opening
    "In 1821 a ship found its way with a book of numbers.":
        "1821年，一艘船靠一本写满数字的书来认路。<bookmark mark='a'/>每个数字都是人手算出来的，再由别人抄写、排版。一处笔误，就可能让你撞上礁石。<bookmark mark='b'/>那一年，查尔斯·巴贝奇和朋友约翰·赫歇尔在核对一些数表，错误一个接一个。<bookmark mark='c'/>巴贝奇说，真希望这些数是蒸汽机算出来的。",
    # ------------------------------------------------------------------ the opening
    "You're tiling a floor, ten metres seventy-one by four metres sixty-two.":
        "你要给一块地面铺砖，长十米七一，宽四米六二。<bookmark mark='a'/>砖必须是正方形，大小一样，而且一块都不想切。<bookmark mark='b'/>一厘米的小砖当然行，可你要用将近五十万块。<bookmark mark='c'/>那么，能铺得下的最大的砖有多大？有一条规则能找到它，而且从来不用猜。",
    # ------------------------------------------------------------------ the opening
    "Next time: proof and counting. We used proofs here without ever saying what a proof is. Part 2 starts with a puzzle that sold millions of copies in 1880. Slide the tiles, and swap the fourteen and the fifteen. Can it be done? An invariant answers, in one line.":
        "下一次：证明与计数。这一部分用了证明，却从没说过证明是什么。第2部分从1880年卖出几百万份的一个谜题开始。滑动方块，把十四和十五对调。做得到吗？一个不变量，一行就答了。",
    # ------------------------------------------------------------------ the opening
    "There are seven problems, with full solutions in the notes. Pause on any of them. The sixth asks you to run our universal machine and change it. The last one, with the star, is research: nobody has finished it.":
        "一共七道题，笔记里有完整解答。随时暂停。第六题请你运行我们的通用机器，再动手改它。最后一题带星号，是研究题：还没有人做完过。",
    # ------------------------------------------------------------------ the opening
    "And this answers Hilbert.":
        "这也回答了希尔伯特。<bookmark mark='a'/>图灵说明了怎样为任何一台机器写出一个逻辑公式，它可证明，当且仅当这台机器停机。<bookmark mark='b'/>所以能判定逻辑的程序，也能判定停机。没有东西能判定停机，所以也没有东西能判定逻辑。<bookmark mark='c'/>判定问题无解。几周之前，丘奇用λ演算得到了同样的答案。莱布尼茨和希尔伯特的梦想到此结束，计算理论从这里开始。",
    # ------------------------------------------------------------------ the opening
    "There's a better way to see a whole run at once. Draw each snapshot as a row of coloured squares, and stack the rows, so that time runs down the page.":
        "有个更好的办法，能一眼看完整个运行过程。把每张快照画成一行彩色方格，一行行叠起来，让时间沿着页面往下走。<bookmark mark='a'/>读写头所在的方格描了边。现在你能从图上读出程序：一路向右走，加号变成一，最后一个一被擦掉。<bookmark mark='b'/>这叫时空图，靠它我们能看几百万步的运行。",
    # ------------------------------------------------------------------ the opening
    "That kind of argument has a name. Something the procedure never changes is called an invariant. Show that it holds at the start, and that every step keeps it, and then it still holds when the procedure stops. We'll use invariants to prove things all through this series.":
        "这种论证有个名字。过程从不改变的东西，叫做不变量。证明它一开始成立，每一步都保住它，那么过程停下时它仍然成立。整个系列里，我们都会用不变量来做证明。",
    # ------------------------------------------------------------------ the opening
    "Babbage's idea was that many tables need only addition. His favourite example was the polynomial x squared plus x plus forty-one.":
        "巴贝奇的想法是，许多数表只需要加法。他最喜欢的例子是多项式 x 平方加 x 加四十一。<bookmark mark='a'/>算出来：四十一，四十三，四十七。在每个值旁边写上到下一个值的差：二，四。再写上差的差：二。<bookmark mark='b'/>对任何二次式，最后这一列永远不变。所以填好头几行之后，每一行新的只要两次加法：一次加出差，一次加出值。不用乘法，也不用动脑子。这是齿轮的活。",
    # ------------------------------------------------------------------ the opening
    "So, what did we find? Euclid's rule, followed without understanding, and a limit on how long it can take. Turing's machine, which checks a palindrome in n squared steps with one tape, and three n with two. A universal machine, which runs any other from its description. Functions alone, bowls of pebbles and a row of cells, all computing the same things. And beyond them all, the halting problem, and a five-state machine whose forty-seven million steps took the world until 2024 to understand.":
        "那么，我们发现了什么？欧几里得的规则，不理解也能照做，而且它要花多久是有上限的。图灵的机器，用一条带子检查回文要 n 平方步，用两条只要三 n 步。一台通用机器，凭描述就能运行任何别的机器。函数、一碗碗石子和一排方格，算的都是同样的东西。而在这一切之外，是停机问题，还有一台五状态的机器，它的四千七百万步，全世界直到2024年才弄明白。",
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
    "Church and Turing had each given a precise definition of computing.":
        "丘奇和图灵各自给出了计算的精确定义。<bookmark mark='a'/>一边是日常的想法：一个职员照着规则能做到的事。另一边是数学对象：图灵机能做到的事。<bookmark mark='b'/>丘奇–图灵论题说，两者是一回事。任何机械程序能计算的，图灵机都能计算。<bookmark mark='c'/>它无法证明，因为等号的一边不是数学。它主张的是：这个定义下对了。",
    # ------------------------------------------------------------------ the opening
    "One impossible problem gives many. Say you want to show that some problem B has no decider.":
        "一个不可能的问题会带出许多个。假设你想证明某个问题 B 没有判定器。<bookmark mark='a'/>找一个程序，把任何停机问题变成一个关于 B 的问题，而且答案相同。那就是你的绿漆。<bookmark mark='b'/>如果 B 有判定器，你就能把两者接起来：先转换，再判定。这就判定了停机，而那是不可能的。<bookmark mark='c'/>所以 B 也没有判定器。这叫做归约，是整个理论里用得最多的工具。",
    # ------------------------------------------------------------------ the opening
    "So, what did we find? Euclid's rule, followed without understanding, and a limit on how long it can take. Turing's machine, which checks a palindrome in n squared steps with one tape, and three n with two. A universal machine, which runs any other from its description. Functions, bowls of pebbles and a row of cells, all computing the same things. And beyond them all, the halting problem, and a five-state machine whose forty-seven million steps took the world until 2024 to understand.":
        "那么，我们发现了什么？欧几里得的规则，不理解也能照做，而且它要花多久是有上限的。图灵的机器，用一条带子检查回文要 n 平方步，用两条只要三 n 步。一台通用机器，凭描述就能运行任何别的机器。函数、一碗碗石子和一排方格，算的都是同样的东西。而在这一切之外，是停机问题，还有一台五状态的机器，它的四千七百万步，全世界直到2024年才弄明白。",
    # ------------------------------------------------------------------ the opening
    "Six states can't be settled the same way, because of machines like this one.":
        "六个状态没法用同样的办法解决，因为有这样的机器。<bookmark mark='a'/>它叫 Antihydra。它有六个状态，还有一个空缺的格子，走到那里就会停机。一位网名 mxdys 的人在2024年6月发现了它。<bookmark mark='b'/>我们让它跑了一亿步。它没有停，带子长到了一万四千格。<bookmark mark='c'/>Racheline 弄清了它在干什么。它记着一个数 h，从八开始，还有一个计数器，从零开始。每一轮，如果 h 是偶数，计数器加二。如果 h 是奇数，就减一。然后 h 增加自己的一半，向下取整。计数器到负一的那一刻，机器恰好停机。一轮比一轮长，所以我们的一亿步只相当于大约二十轮。",
    # ------------------------------------------------------------------ the opening
    "Lovelace saw further than arithmetic.":
        "洛夫莱斯看到了算术以外的东西。<bookmark mark='a'/>她写道，这台机器编织代数的图案，就像织机编织花朵和叶子。<bookmark mark='b'/>而且不一定非得是数字。如果乐音之间的关系能用它的记号写出来，它也许能谱出精巧的乐曲。<bookmark mark='c'/>她也划了一条线：这台机器不会原创任何东西。我们知道怎样命令它，它就做什么。一个世纪后，图灵会点名回应她。<bookmark mark='d'/>但巴贝奇和洛夫莱斯都没有问过，这样的命令究竟能做到什么。这样一台机器所能计算的一切，是什么？这个问题来自数学的基础。",
    # ------------------------------------------------------------------ the opening
    "Turing then argued that you can simplify further and lose nothing that matters. The page can be one long row of squares: a tape, with no end in either direction. The person's attention becomes a head, sitting on one square. Their state of mind becomes one of a few numbered states. What's left is a machine.":
        "图灵接着论证，还可以进一步简化，而不会丢掉任何要紧的东西。纸可以变成长长一排方格：一条带子，两头都没有尽头。人的注意力变成一个读写头，停在一个方格上。人的心态变成几个编了号的状态之一。剩下的，就是一台机器。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "A music box plays one tune, the one its pins were cut for. If you want another tune, you need another box.":
        "音乐盒只会奏一支曲子，就是它的针脚刻好的那一支。想听别的，就得再买一个盒子。<bookmark mark='a'/>唱机不一样。换一张唱片，同一台机器就放出新的东西。<bookmark mark='b'/>曲子变成了可以携带、复制、寄给朋友的东西。<bookmark mark='c'/>1936年，每一台计算机器都是音乐盒。图灵想出了怎样造唱机。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "Two people are having an argument, and each is sure the other is wrong.":
        "两个人在争论，都认定对方错了。<bookmark mark='a'/>十七世纪，戈特弗里德·莱布尼茨梦想过一种更好的办法：把双方的话都用精确的符号写下来。<bookmark mark='b'/>这样谁也不用嚷嚷。他们可以拿起笔说：我们来算一算吧。<bookmark mark='c'/>两百多年后，当时最有名的数学家之一想为整个数学做到这件事。",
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
    # ------------------------------------------------------------------ the opening
    "You'll meet all of this again. The universal machine becomes the computer we build in Part 6. Things that never change, and things that can only shrink, become the proofs of Part 2. The machine's table of states becomes the finite automaton, which reads text. The lambda calculus grows into the theory of types. The diagonal trick and the green paint run through Parts 25 to 27. And the question of speed becomes the theory of complexity, which quantum computers now put to the test.":
        "这一切你都会再遇到。通用机器会变成我们在第6部分造的计算机。不变的量和只能变小的量，会变成第2部分的证明。机器的状态表会变成有限自动机，用来读文本。λ演算会长成类型理论。对角线的窍门和那罐绿漆，贯穿第25到27部分。而关于速度的问题会变成复杂性理论，如今量子计算机正在检验它。",
    # ------------------------------------------------------------------ the opening
    "Somewhere above six states, it stops being hard to know and becomes impossible.":
        "在六个状态以上的某处，知道答案不再是难，而是不可能。<bookmark mark='a'/>造一台图灵机，搜索集合论公理的每一个证明，发现矛盾就停机。如果公理是一致的，它就永远不停。但根据哥德尔定理，公理自己证明不了这一点。所以它们无法确定这么大的机器的忙碌海狸值。<bookmark mark='b'/>2016年，亚当·耶迪迪亚和斯科特·阿伦森造出了这样一台有七千九百一十个状态的机器。后来别人把它缩小了：2024年到六百三十六，2025年到四百三十二，不过最新的几台还没有经过形式化验证。<bookmark mark='c'/>所以忙碌海狸在五以内是已知的，到六是未知的，到432就是不可知的了。没有人说得清，界线究竟在哪里。",
    # ------------------------------------------------------------------ the opening
    "How likely is that? Pretend that odd and even are fair coin tosses. Let q be the chance that the counter ever falls by one below where it stands.":
        "这有多大可能？假装奇和偶是公平的抛硬币。设 q 是计数器有朝一日比现在低一的概率。<bookmark mark='a'/>一半的情况，第一次抛就降下去了。否则它升二，接着必须降三次，每次的概率都是 q。所以 q 等于二分之一，加上二分之一 q 的立方。<bookmark mark='b'/>解出来，q 大约是零点六一八，也就是黄金比例的倒数。<bookmark mark='c'/>计数器在 c 的时候，要降 c 加一次。在我们的一百万轮之后，这个概率是十的负十万四千次方。<bookmark mark='d'/>所以 Antihydra 几乎肯定永远不停。但这并不是抛硬币。每一次都由算术决定，而没有人能证明它们的表现像硬币。它是考拉兹猜想的亲戚，那个猜想也还没解决。在有人证明之前，BB(6) 就是未知的。",
    # ------------------------------------------------------------------ the opening
    "The five-state record is forty-seven million, one hundred and seventy-six thousand, eight hundred and seventy steps. To be sure of it, you must show that the machines still running never stop. How?":
        "五状态的纪录是四千七百一十七万六千八百七十步。要确定这一点，就得证明那些还在运行的机器永远不会停。怎么证明？<bookmark mark='a'/>造一个陷阱。找一组格局：它包含起点，任何一步都走不出去，里面又没有停机格局。这样机器就永远被困住了。<bookmark mark='b'/>bbchallenge 协作组写了一些叫“判定器”的程序，专门寻找这样的陷阱。有的机器会重复自己。有的也重复，但沿着带子挪了位置。有的带子永远只由几种小块拼成。<bookmark mark='c'/>大约一亿台五状态机器里，除了十三台，都被判定器拿下了。那十三台每一台都需要单独论证。每一步证明都由一个叫证明助手的程序检查过。",
    # ------------------------------------------------------------------ the opening
    "Now connect the two. <bookmark mark='a'/> Take a yes-or-no problem, like: is this a palindrome? Go down our list of strings, and write a one for yes and a zero for no. Empty string, yes. Zero, yes. One, yes. Zero zero, yes. Zero one, no. So a problem is an endless sequence of zeros and ones, and every such sequence is some problem. <bookmark mark='b'/> Sequences can't be listed, and programs can. So there are strictly more problems than programs. <bookmark mark='c'/> In a precise sense, almost all problems can't be solved by any program. But this argument doesn't name a single one. Turing named one, and it's a problem you would very much like to solve.":
        "现在把两者连起来。<bookmark mark='a'/>拿一个是非问题，比如：这是回文吗？沿着我们的字符串清单往下走，是就写一，不是就写零。空串，是。零，是。一，是。零零，是。零一，不是。所以一个问题就是一串无穷的零和一，而每一串这样的序列也都是某个问题。<bookmark mark='b'/>序列列不完，程序列得完。所以问题严格地多于程序。<bookmark mark='c'/>在精确的意义上，几乎所有问题都没有任何程序能解决。但这个论证没有指出其中任何一个。图灵指出了一个，而且是你非常想解决的那种。",
    # ------------------------------------------------------------------ the opening
    "Here is a small machine as a table: four rules. Keep an eye on it, we'll meet it again.":
        "这是一台小机器，写成一张表：四条规则。留意它，我们还会遇到。<bookmark mark='a'/>因为表是有限的，我们可以把它写成一行文字。用竖划给状态编号：A 是一划，B 是两划，停机就是什么都不写。每条规则写成：状态、读到的符号、写下的符号、方向、下一个状态。中间用竖线隔开，末尾加一个井号。<bookmark mark='b'/>看第一条规则：在 A 读到零，写一，右移，转到 B。它变成：一，竖线，零，竖线，一，竖线，R，竖线，一一，井号。<bookmark mark='c'/>四条都这样做。这行文字现在就是整台机器。我们叫它 M 的描述，写的时候加尖括号。",
    # ------------------------------------------------------------------ the opening
    "Here it is, written precisely. A Turing machine has a finite set of states. One is the start, and one or more mean stop. It has a finite alphabet of symbols for the tape, and one of them is the blank. All its behaviour is in one table, called the transition function.":
        "精确地写下来就是这样。图灵机有一组有限的状态。其中一个是起始状态，还有一个或几个表示停机。它有一个有限的带上符号表，其中一个是空白。它的全部行为都在一张表里，叫做转移函数。<bookmark mark='a'/>你查当前的状态和看到的符号。表给你三样东西：写什么，往哪边移，下一个状态是什么。<bookmark mark='b'/>整台机器的一张快照叫做格局：状态、带子，还有读写头的位置。运行机器，就是一遍又一遍地查表，直到到达停机状态，如果它有到达的那一天。",
    # ------------------------------------------------------------------ the opening
    "The first two wishes did not survive long, and the timing was cruel.":
        "前两个愿望没能活多久，而且时机很残酷。<bookmark mark='a'/>1930年9月7日，在柯尼斯堡，二十四岁的库尔特·哥德尔宣布：算术中有一些真命题，是它自己证明不了的。<bookmark mark='b'/>第二天，在同一座城市，希尔伯特发表了广播讲话。结尾是：我们必须知道，我们必将知道。<bookmark mark='c'/>哥德尔的想法是这样的。他在算术内部造出一个命题 G，它说的是自己：我没有证明。<bookmark mark='d'/>假设 G 有证明。那它就是假的，系统也就证明了一个假命题。所以如果系统是一致的，G 就没有证明。可这正是 G 所说的。所以 G 是真的，却无法证明。完备性是不可能的。",
    # ------------------------------------------------------------------ the opening
    "In the 1920s that mathematician, David Hilbert, set out what he wanted. There were three wishes.":
        "二十世纪二十年代，这位数学家，大卫·希尔伯特，说出了他想要的东西。一共三个愿望。<bookmark mark='a'/>凡是真的都能证明。这叫完备性。<bookmark mark='b'/>凡是矛盾的都证明不出来。这叫一致性。<bookmark mark='c'/>还要有一个机械的程序，对任何命题都能告诉你它能不能被证明。这叫可判定性。<bookmark mark='d'/>1928年，在和威廉·阿克曼合写的教科书里，第三个愿望变成了一个精确的问题：给出一个程序，输入任何一阶逻辑公式，在有限步内判定它是否有效。他们称之为数理逻辑的主要问题。",
    # ------------------------------------------------------------------ the opening
    "In 1843 Ada Lovelace translated an Italian article about the Analytical Engine. She added seven notes of her own, three times as long as the article.":
        "1843年，埃达·洛夫莱斯翻译了一篇关于分析机的意大利文章。她加了七条自己的注释，篇幅是原文的三倍。<bookmark mark='a'/>最后一条注释 G，写出了这台机器怎样计算伯努利数。它们是这个级数的系数，在数学里到处出现。<bookmark mark='b'/>每一个都由前面所有的推出来。所以她的程序是一个循环，每一圈都重复使用存储部里的同一些位置。<bookmark mark='c'/>这就是它们，精确算出来的。她的表止于负三十分之一，她叫它 B7，我们今天叫 B8。这是第一个公开发表的通用机器程序，而那台机器并不存在。",
    # ------------------------------------------------------------------ the opening
    "Babbage built a working piece of his Difference Engine. Then he designed something far more ambitious: the Analytical Engine.":
        "巴贝奇造出了差分机的一部分，而且能用。然后他设计了一台野心大得多的机器：分析机。<bookmark mark='a'/>它有一个存储部，能放一千个四十位的数。<bookmark mark='b'/>它有一个运算部，对从存储部取来的数做算术。<bookmark mark='c'/>打孔卡片告诉它做什么。这是他从雅卡尔织机借来的，那种织机用一串串卡片织出花样。<bookmark mark='d'/>而且，这台机器能根据结果跳过或重复卡片。它会分支，也会循环。<bookmark mark='e'/>用今天的话说，就是内存、处理器、程序和输出。它从未造出来，巴贝奇1871年去世时还在改设计。不过在1991年，伦敦科学博物馆按图纸造出了他的一台差分机。它能用。",
    # ------------------------------------------------------------------ the opening
    "And why does it ever stop?":
        "那它为什么总会停下来？<bookmark mark='a'/>看看这些余数。每一个都比前一个小：四百六十二，一百四十七，二十一，零。<bookmark mark='b'/>对任何两个数都是这样，而且余数不可能是负的。<bookmark mark='c'/>整数不可能一直往下走却永远到不了零，所以最多 b 步，规则就停了。要证明一个循环会结束，通常就用这个办法：找到一个每转一圈就变小、又不能小于零的量。",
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
    # ------------------------------------------------------------------ Hook
    "Here is a game for someone who knows nothing about numbers.":
        "这是一个给完全不懂数字的人玩的游戏。两堆石子。<bookmark mark='a'/>一条规则：如果两堆不一样多，就从大的那堆里拿走和小的那堆一样多的石子。<bookmark mark='b'/>两堆一样多时，停。",

    "Twenty-four and eighteen. The left pile is bigger":
        "24和18。左边那堆大，所以从里面拿走18颗。<bookmark mark='a'/>6和18：现在右边大了，从右边拿走6颗。<bookmark mark='b'/>6和12：再拿走6颗。<bookmark mark='c'/>6和6。两堆一样多，游戏结束。",

    "The player has computed something.":
        "玩家算出了一样东西。<bookmark mark='a'/>6是24和18的最大公约数：能同时整除两者的最大的数。<bookmark mark='b'/>这就是欧几里得算法，大约两千三百年前写下来的。而玩家根本不需要知道什么是约数，只需要遵守规则。",

    "Moving pebbles by rule is an old way of thinking.":
        "按规则移动石子，是一种很古老的思考方式。<bookmark mark='a'/>拉丁语里，石子叫作calculus。罗马商人在画着横线的算板上用石子计数：<bookmark mark='b'/>最下面一条线上的石子算1，往上一条算10，再往上算100，再往上算1000。<bookmark mark='c'/>“计算”，字面意思就是移动石头。",

    "In 1928 the mathematician David Hilbert, with Wilhelm Ackermann":
        "1928年，数学家大卫·希尔伯特和威廉·阿克曼一起提问：能不能用这种方式完成全部数学？<bookmark mark='a'/>有没有一种机械的程序，一套像摆弄石子一样摆弄符号的规则，<bookmark mark='b'/>对任何一个表述精确的数学命题，都能在有限步之内判定它是否为真？<bookmark mark='c'/>这样的程序只要摇一摇手柄，就能一下子解决所有悬而未决的问题。<bookmark mark='d'/>希尔伯特称之为判定问题，Entscheidungsproblem，他期待答案是“能”。",

    "Eight years later, a twenty-three-year-old in Cambridge":
        "八年后，剑桥一位23岁的年轻人阿兰·图灵寄出了他的答案。<bookmark mark='a'/>答案是“不能”。这样的程序不可能存在。<bookmark mark='b'/>但为了证明这一点，图灵必须先说清楚，机械的程序到底是什么。他给出的定义是一台机器：一条写着符号的纸带，一个每次读写一个符号的读写头，和一张有限的规则表。<bookmark mark='c'/>他发明这台机器，是为了说明机器做不到什么。结果它成了此后每一台计算机的蓝图。",

    "This is Part 1 of Computer Science, Built:":
        "这是《计算机科学，从零搭建》的第1部分。全系列61讲，从这里出发，从“什么是计算”这个问题开始，用一种逻辑门搭出一台能工作的计算机，一直爬到支撑互联网的那些系统。<bookmark mark='a'/>这一部分讲：机器出现之前的算法，巴贝奇和洛夫莱斯的计算引擎；希尔伯特的问题，以及图灵机，我们会亲手给它编程；为什么增加纸带或换别的设计都不会增加能力，以及能运行任何其他机器的通用机；λ演算、计数器机和元胞自动机，以及丘奇–图灵论题；为什么问题比程序多，停机问题，还有忙碌海狸。最后，是这个系列将要搭建的东西。",

    # ------------------------------------------------------------------ Algorithms
    "Chapter one. Algorithms before machines.":
        "第1章。机器出现之前的算法。",

    "Euclid's rule from the opening, with a short cut.":
        "开场那条欧几里得规则，加一个捷径：不要一次又一次地拿走小的那堆，而是一次拿走它能装下的最多份，留下余数。<bookmark mark='a'/>把它画成图。一个长方形，1071乘462。<bookmark mark='b'/>切下尽可能多的边长462的正方形：能切两个。<bookmark mark='c'/>剩下一条宽147的长条。这就是余数：1071等于2乘462，再加147。",

    "Now the strip is the new rectangle.":
        "现在这条长条就是新的长方形。从里面切边长147的正方形：能切3个。<bookmark mark='a'/>余下的是一条高21的窄条。<bookmark mark='b'/>从窄条里切边长21的正方形。<bookmark mark='c'/>正好切7个，什么也不剩。<bookmark mark='d'/>所以边长21的正方形能铺满窄条，因而铺满长条，因而铺满整个长方形。21就是1071和462的最大公约数。",

    "Why does this work for any two numbers?":
        "为什么对任何两个数都成立？<bookmark mark='a'/>规则的一步把a写成q份b，加上余数r。<bookmark mark='b'/>任取一个同时整除a和b的数d，它就整除a减q乘b，也就是r。<bookmark mark='c'/>反过来，任何同时整除b和r的数，也整除q乘b加r，也就是a。<bookmark mark='d'/>所以数对a、b和数对b、r的公约数完全相同，最大公约数也就相同。每一步都改变了数，却没有改变答案。<bookmark mark='e'/>当余数变成0，答案就摆在眼前：21和0的最大公约数是21。",

    "That kind of argument has a name.":
        "这种论证有个名字。程序从不改变的东西，叫作不变量。证明它在开始时成立，并且每一步都保持它，那么程序停下时它也成立。在整个系列里，我们都会用不变量来证明电路、算法，乃至整个分布式系统是正确的。",


    'f"How many steps does it take?':
        "要走多少步？这里是233以内的每一对数，按所需步数上色，全部算出来的。<bookmark mark='a'/>对角线上，一步。靠近坐标轴，步数很少。那些明亮的射线是困难的情形。<bookmark mark='b'/>最坏的情形落在相邻的斐波那契数上，那里每个商都是1，余数缩小得尽可能慢：这里最难的一对，{say(max(a_, b_))}和{say(min(a_, b_))}，要走{int(grid.max())}步。<bookmark mark='c'/>1844年，加布里埃尔·拉梅把它变成了一条定理：步数不超过较小那个数的十进制位数的5倍。这是最早的关于算法要花多长时间的证明之一，第16部分会把这个问题变成一整门学科的中心。",

    "The word algorithm itself comes from a name.":
        "“算法”这个词本身来自一个人名。<bookmark mark='a'/>大约公元825年，在巴格达，穆罕默德·伊本·穆萨·花拉子米写了一本书，后来教会了欧洲用印度–阿拉伯数字计算。他的名字在拉丁语里变成了Algoritmi，于是一条计算规则就叫作algorithm，算法。<bookmark mark='b'/>一千多年里，它只是一个词，而不是一个定义：一张有限的、精确的指令清单，一个职员不必理解，也能一步步执行，并且会带着答案停下来。<bookmark mark='c'/>拿来用，够了；拿来证明什么，不够。精确要精确到什么程度？谁来决定哪些需要理解？一步可以做多少事？只有当有人想证明某个问题根本不存在算法时，这些问题才变得要紧。而这正是这个故事要去的地方。",

    # ------------------------------------------------------------------ Engines
    "Chapter two. The engines.":
        "第2章。计算引擎。",

    "For centuries, anyone who navigated a ship or aimed a cannon":
        "几百年里，凡是驾船航海或者瞄准大炮的人，都要用印好的数表：对数、潮汐、星辰的位置。<bookmark mark='a'/>这些表是手算的，算的人职业名称就叫“计算员”，computer，而表里错误百出。<bookmark mark='b'/>1821年，查尔斯·巴贝奇和约翰·赫歇尔花了一整天，把两位职员的计算互相核对，不断发现错误。巴贝奇后来回忆，他当时说：我真希望这些计算是用蒸汽完成的。",

    "Babbage's idea was that many tables need only addition.":
        "巴贝奇的想法是：许多数表只需要加法。拿他最喜欢的演示来说，多项式x平方加x加41。<bookmark mark='a'/>把它列成表：41、43、47。每个值旁边写上它和下一个值的差：2、4。再写差的差：2。<bookmark mark='b'/>对任何二次多项式，二阶差分都是常数。所以只要前几行就位，每一个新行都只需两次加法：把常数加到差上，再把差加到值上。不用乘法，不用思考：这是齿轮的活。",

    "Watch the engine turn.":
        "看引擎转动。2流进差分那一列，差流进数值那一列，一个新值出现了：53、61、71。<bookmark mark='a'/>再快一点。直到x等于39，每一个值都是素数，这正是这个多项式出名的原因。<bookmark mark='b'/>到x等于40，它给出1681，也就是41的平方。引擎不在乎，它只管做加法。",

    "Babbage built a working piece of his Difference Engine.":
        "巴贝奇造出了差分机能工作的一部分。然后他设计了一样雄心大得多的东西。<bookmark mark='a'/>分析机有一个存储器，能存一千个40位的数，<bookmark mark='b'/>还有一个运算器，对从存储器取来的数做算术。<bookmark mark='c'/>它由打孔卡片控制，这是从雅卡尔织布机借来的，织布机用一串卡片织出花纹。<bookmark mark='d'/>最关键的是，分析机可以根据某个结果跳过或重复卡片：它能分支，也能循环。<bookmark mark='e'/>用今天的话说：内存、处理器、程序和输出。它从来没有造出来；巴贝奇1871年去世时还在修改设计。直到1991年，伦敦科学博物馆才按他的图纸造出了一台差分机。它能工作。",

    "In 1843 Ada Lovelace translated an Italian article":
        "1843年，埃达·洛夫莱斯翻译了一篇介绍分析机的意大利文章，并加上了她自己写的七条注释，篇幅是原文的三倍。<bookmark mark='a'/>最后一条，注释G，完整地推演了分析机如何计算伯努利数，也就是这个级数的系数，它们在数学里随处可见。<bookmark mark='b'/>伯努利数满足一个递推关系：每一个都由前面所有的数得出。所以程序是一个循环，存储器里的变量每一轮都被重复使用。<bookmark mark='c'/>这里是精确算出来的结果。她的表格止于她称为B7的那一个，今天写作B8：负三十分之一。这是为通用机器发表的第一个程序，写给一台当时并不存在的计算机。",

    "Lovelace saw further than the arithmetic.":
        "洛夫莱斯看得比算术更远。<bookmark mark='a'/>她写道，分析机编织代数的图案，就像织布机编织花朵和叶子。它的运算对象根本不必是数：<bookmark mark='b'/>如果乐音之间的关系能用它的记号表达，它也许能创作精致复杂的乐曲。是符号，而不只是数。<bookmark mark='c'/>她也划了一条线：分析机不创造任何东西；我们知道怎样命令它做什么，它就做什么。一个世纪后，图灵会点名回应她的这个反对意见。<bookmark mark='d'/>但请注意，巴贝奇和洛夫莱斯都没有问：这样的命令究竟能做到什么？这样一台机器所能计算的一切，构成一个怎样的集合？这个问题来自一个完全不同的地方：数学的基础。",

    # ------------------------------------------------------------------ Hilbert
    "Chapter three. Hilbert's question.":
        "第3章。希尔伯特的问题。",

    "The dream is older than any machine.":
        "这个梦想比任何机器都古老。<bookmark mark='a'/>大约1685年，戈特弗里德·莱布尼茨设想了一种语言，每一个思想都能在其中被精确地写下，还有一套用它来推理的演算。<bookmark mark='b'/>他写道，如果哲学家们意见不合，他们不必争吵。他们会拿起石板坐下来，说：让我们算一算。",

    "Two centuries later, logic became exact enough to try.":
        "两个世纪后，逻辑终于精确到可以一试了。<bookmark mark='a'/>1879年，戈特洛布·弗雷格发表了第一套完整的逻辑形式语言。一个命题是一串符号。一个证明是一列命题，其中每一行都按照一小组固定规则，从前面的行推出。<bookmark mark='b'/>凡人皆有一死；苏格拉底是人；于是，把第一个前提实例化，再用肯定前件式，苏格拉底会死。<bookmark mark='c'/>每一行是否成立，都可以按规则检查，不需要理解：一个职员，或者一台机器，就能检查一个证明。<bookmark mark='d'/>问题是，机器能不能也找到一个证明。",

    "In the 1920s David Hilbert, the most influential mathematician":
        "20世纪20年代，当时最有影响力的数学家大卫·希尔伯特提出了一个纲领，要把全部数学建立在这样的基础上。他想要三样东西。<bookmark mark='a'/>完备性：每个真命题都能被证明。<bookmark mark='b'/>一致性：不能证明出矛盾。<bookmark mark='c'/>还有可判定性：一个机械的程序，给它任何命题，它都能判定这个命题能否被证明。<bookmark mark='d'/>在他和威廉·阿克曼1928年合写的教科书里，第三个愿望成了一个精确的问题：给出一个程序，它接受任何一阶逻辑公式，在有限步内判定它是否普遍有效。他们称之为数理逻辑的主要问题。",

    "The first two wishes did not survive long":
        "前两个愿望没过多久就破灭了，时机还格外残酷。<bookmark mark='a'/>1930年9月7日，在柯尼斯堡的一次会议上，24岁的库尔特·哥德尔宣布：算术中存在它自己无法证明的真命题。<bookmark mark='b'/>第二天，在同一座城市，希尔伯特发表了一次广播讲话，结尾是：我们必须知道，我们必将知道。<bookmark mark='c'/>哥德尔的想法，用一张图来说：他在算术内部构造了一个命题G，它谈论自己，说：我没有证明。<bookmark mark='d'/>如果G有证明，它就是假的，系统就证明了一个假命题。所以，只要系统是一致的，G就没有证明，而这恰恰是它所说的。G为真，却不可证。完备性是不可能的。我们会在第25部分，用这一部分搭建的东西，正式证明它。",

    "Gödel had not answered the third question":
        "哥德尔没有回答第三个问题，也就是判定问题，而它难是有原因的。<bookmark mark='a'/>要证明某个程序存在，你把它写出来，检查它能用就行。<bookmark mark='b'/>要证明程序不存在，你必须精确地说明什么算作程序，涵盖每一个可能的程序，然后把它们全部排除。当时没有人有机械程序的定义。<bookmark mark='c'/>1936年，前后只隔了几个星期，两个人各自给出了一个定义。在普林斯顿，阿隆佐·丘奇，用一套函数的演算。在剑桥，阿兰·图灵，用一台机器。两人都回答了希尔伯特：不能。我们从图灵的定义开始，因为他的定义是你能动手造出来的。",

    # ------------------------------------------------------------------ Machine
    "Chapter four. Turing's machine.":
        "第4章。图灵机。",

    "Turing's definition came from looking at a person computing.":
        "图灵的定义，来自观察一个正在计算的人。<bookmark mark='a'/>他写道，计算通常是在纸上写符号，我们可以设想纸被分成方格，就像小孩的算术本。<bookmark mark='b'/>这个人实际上在做什么？<bookmark mark='c'/>他写的符号来自某个有限的符号库。<bookmark mark='d'/>他每次只注意少数几个方格；多记一点账，就可以只注意一个。<bookmark mark='e'/>他只有有限多种要紧的心理状态：比如，记着一个进位。<bookmark mark='f'/>每一步都很简单：改掉他正看着的那个符号，把注意力移到附近的方格，也许再改变一下心理状态。",

    "Turing then argued that nothing essential is lost":
        "图灵接着论证，再进一步简化，也不会丢掉任何本质的东西。纸页可以是一长排方格，一条纸带，向两个方向都无限延伸。人的注意力变成一个读写头，停在一个方格上。他的心理状态变成有限多个状态之一。剩下的，就是一台机器。",

    "Here it is, written precisely.":
        "把它精确地写出来。一台图灵机有一个有限的状态集合，其中有一个开始状态和一个或多个停机状态；还有一个有限的纸带符号表，其中有一个空白符号。它的全部行为就是一张表：转移函数。<bookmark mark='a'/>在状态q下，读到符号a，这张表给出三样东西：要写的符号，移动的方向，以及下一个状态。<bookmark mark='b'/>格局是一张快照：状态、纸带，以及读写头的位置。运行这台机器，就是反复用这张表从一个格局走到下一个格局，直到进入停机状态，如果它会进入的话。",

    "Let's program one.":
        "我们来编一个程序。用一进制表示数：3就是111。<bookmark mark='a'/>纸带上写着3、一个加号、2。读写头从第一个方格开始，处于状态A。<bookmark mark='b'/>程序是五条规则。<bookmark mark='c'/>在状态A，向右走过所有的1。遇到加号，改写成1，切换到状态B。这就把两个数接在了一起，只是多了一个1。<bookmark mark='d'/>在状态B，向右走到头，退回一格，在状态C里擦掉最后一个1，然后停机。",

    'f"Now run it, one step at a time.':
        "现在运行它，一次一步。每一步：找到当前状态和符号对应的规则，写，移动，换状态。<bookmark mark='a'/>{d['steps']}步之后，机器停机，纸带上有五个1。三加二等于五，而机器里没有任何部分知道数是什么。",

    "There is a better way to see a whole run at once.":
        "有一种更好的办法，能一眼看到整个运行过程。把每个格局画成一行彩色方格，把这些行叠起来，让时间沿着页面向下流。<bookmark mark='a'/>读写头所在的方格加了边框。你能从图上读出程序：向右穿过所有的1，加号变成1，到头折返，擦掉最后一个1。<bookmark mark='b'/>有了这种时空图，我们就能看几百万步的运行；要是一步一步地看，得看好几年。",

    "One more machine, the simplest possible.":
        "再看一台机器，最简单的那种。一条规则：在状态A，读到空白，写空白，右移，留在状态A。<bookmark mark='a'/>它永远不会进入停机状态。它永远向右走，它的时空图是一条永不结束的对角线。<bookmark mark='b'/>图灵机可能停机，也可能永远运行下去，而光看规则表，并不会告诉你是哪一种。运行和停机之间的这道缝隙，就是这一部分整个后半段所在的地方。",

    # ------------------------------------------------------------------ Programming
    "Chapter five. Programming with a table.":
        "第5章。用一张表编程。",

    "A harder program. Given a string of zeros and ones":
        "一个难一点的程序。给定一串0和1，判定它是不是回文：正着读和反着读一样。<bookmark mark='a'/>0110，是。1001001，是。0111，不是。<bookmark mark='b'/>一个人可能会这样做：擦掉第一个符号并记住它；跑到另一头；检查最后一个符号是否相同，然后擦掉它；跑回来；重复，直到什么都不剩。<bookmark mark='c'/>难办的词是“记住”。机器除了纸带和自己的状态，没有别的记忆。",

    "So the memory goes into the state.":
        "所以记忆就放进状态里。这是用图画出来的整个程序：每个圆圈是一个状态，每个箭头是一条规则，标着读到的符号、要写什么、往哪边走。<bookmark mark='a'/>状态have0的意思是：我擦掉了一个0，正把这件事带到另一头。have1是它的孪生兄弟。<bookmark mark='b'/>到了另一头，want0检查最后一个符号是不是0，擦掉它，交给back，back再回到开头。<bookmark mark='c'/>任何不匹配都转到reject。符号用完了就转到accept。八个工作状态，十八条规则。",

    'f"Run it on zero one one zero.':
        "在0110上运行它。看那个亮起的状态，如何带着被擦掉的符号穿过纸带。<bookmark mark='a'/>第一趟：擦掉0，带到另一头，匹配，擦掉，回来。<bookmark mark='b'/>第二趟：对两个1做同样的事。<bookmark mark='c'/>什么都不剩了：接受，共{len(hist) - 1}步。",

    "How long does this take? Here is a longer run":
        "这要花多长时间？这是一次更长的运行，画成时空图：输入有24个符号，时间向下流。<bookmark mark='a'/>每一趟，读写头都要在剩下的整段输入上来回走一遍，而每一趟比上一趟短两格：一条长长的锯齿。<bookmark mark='b'/>在长度不超过60的每一种输入上实测，步数随长度的平方增长：大约是n平方的一半。输入长一倍，机器就要花四倍的时间。",

    "Is that just a clumsy program? No.":
        "这只是程序写得笨吗？不是。<bookmark mark='a'/>1965年，弗雷德里克·亨尼证明：任何识别回文的单带图灵机，在某些输入上都需要与n平方成正比的步数。<bookmark mark='b'/>思路是：输入的前一半必须和后一半作比较。这是n/2个比特的信息，必须穿过纸带的中点。<bookmark mark='c'/>但能穿过中点的只有读写头，它带着自己的状态，而状态只有常数个比特。所以读写头必须多次穿过中点，而在远离中点的地方，每一次穿越都要走很长的路。<bookmark mark='d'/>这是复杂性理论中最早的下界之一：证明某件事在这台机器上无法快速完成。第27部分会把它发展成一整套理论，通信复杂性。而绕过它最显然的办法，是给机器第二条纸带。",

    # ------------------------------------------------------------------ Robust
    "Chapter six. More tapes, same power.":
        "第6章。更多纸带，同样的能力。",

    "Give the machine a second tape, with its own head.":
        "给机器第二条纸带，带着它自己的读写头。现在一条规则读取两个读写头下的符号，在两条纸带上写，并移动两个读写头，各自向左或向右。<bookmark mark='a'/>回文变得很容易。把输入复制到第二条纸带上。把第一条纸带倒回去。然后比较：第一条正着读，第二条反着读，同时进行。",

    "f'On zero one one zero it takes":
        "在0110上，它要走{len(hist) - 1}步，和单带一样。但锯齿不见了：每个读写头只穿过输入固定的几次。",

    "Measured on every length up to sixty: with one tape":
        "在不超过60的每一种长度上实测：单带时，步数像n平方的一半那样增长。双带时，恰好是3n加3。<bookmark mark='a'/>所以第二条纸带让机器更快，而亨尼的定理说，没有任何单带程序能追上。那它是否也让机器更强大：两条纸带能不能算出一条纸带算不出的东西？",

    "No. Here is why.":
        "不能。原因如下。<bookmark mark='a'/>任取双带机器的一个格局。<bookmark mark='b'/>把两条纸带并排写到一条纸带上，中间用一个标记符号隔开。用一个点标出每个读写头的位置：带点的0只不过是更大的符号表里的又一个符号。<bookmark mark='c'/>为了模拟一步，单个读写头先向右扫过所有内容，把带点的符号收集到自己的状态里，<bookmark mark='d'/>然后扫回来，写下新的符号并移动那些点。如果一个点撞上了分隔符，就把纸带往后挪，腾出地方。",

    'f"Each simulated step costs a sweep over everything written so far':
        "每模拟一步，都要扫过目前写下的全部内容，而t步之后，内容最多约t格。所以t步变成了大约t的平方步。<bookmark mark='a'/>这是在回文机器上真正运行的模拟：它的步数按平方增长，在长度60时，大约是双带步数平方的{ratio:.1f}倍。慢，慢得多；但它算出的答案完全一样。",

    "The same trick works for every variation anyone proposed.":
        "同样的技巧，对人们提出过的每一种变体都管用。<bookmark mark='a'/>向两个方向无限延伸的纸带：把它对折成两条轨道。更多的符号：把每个符号写成几位二进制数。原地不动的移动：右移一格再移回来。多条纸带：轨道加上点。二维纸带，或者可以按地址跳来跳去的内存：把它排成一行。<bookmark mark='b'/>每一种附加功能，都能被普通的图灵机模拟，最坏也只是多项式级的减速。可计算的东西，一样也没有变。",

    "One more variation, and the most important.":
        "再看一种变体，也是最重要的一种。让规则表在某些格局下提供好几种可能的动作，机器可以任选其一。一次运行就不再是一条线，而是一棵可能性之树。<bookmark mark='a'/>规定：只要有任何一个分支接受，机器就接受。<bookmark mark='b'/>这仍然算不出任何新东西：一台确定性机器可以一层一层地探索这棵树，直到找到接受的分支。但t步之后，这棵树可能有2的t次方个分支，显然的模拟要花指数时间。这个指数能否总是避免，是计算机科学中最著名的未解问题，P对NP：第26部分。",

    # ------------------------------------------------------------------ Universal
    "Chapter seven. The universal machine.":
        "第7章。通用机。",

    "Here is the busy beaver with two states from earlier":
        "这是前面那台两状态的忙碌海狸，写成表：四条规则。图灵机的规则表是有限的，所以它能写成一串符号。<bookmark mark='a'/>一种写法：用一进制给状态编号，A是1，B是11，停机是空串。每条规则依次写出它的状态、读到的符号、写下的符号、方向和下一个状态，用竖线隔开，每条规则以井号结尾。<bookmark mark='b'/>第一条规则，A读到0，写1，右移，转到B，就变成：1，竖线，0，竖线，1，竖线，R，竖线，11，井号。<bookmark mark='c'/>四条都这样写。整台机器现在就是这一串符号。把它记作尖括号M：M的描述。",

    'f"Now the key idea.':
        "现在是关键的想法。<bookmark mark='a'/>通用机U接受两个输入：任意一台机器M的描述，和一个输入w。它做的事和M在w上做的完全一样。M停机，它才停机，并且留下同样的输出。<bookmark mark='b'/>用符号写：U作用于M的描述和w，等于M作用于w。图灵在1936年的同一篇论文里就造出了一台，他的不可能性证明都依赖于它。<bookmark mark='c'/>这是我们的这一台，为本系列编写，并在它运行的每一台机器上测试过：{d['u_states']}个状态，{d['u_rules']}条规则，三条纸带。第一条存放描述。第二条是M的纸带。第三条用一进制存放M的当前状态。",

    "Watch it work. At the start, tape three says":
        "看它工作。开始时，第三条纸带说M处在状态1，也就是A，而第二条纸带上M的读写头读到空白。<bookmark mark='a'/>U沿着描述走，把每条规则的状态和第三条纸带一笔一笔地比较。第一条规则匹配：状态A，读到0。<bookmark mark='b'/>于是U把它用到第二条纸带上：写1，右移。然后把规则的下一个状态11复制到第三条纸带上，再倒带。这就是M的一步。",

    'f"Faster now. Every step of M costs U':
        "加快速度。M的每一步，都要U把描述扫一遍。<bookmark mark='a'/>M走6步就停机，纸带上有四个1。U要走{say(d['u_steps'])}步才做到同样的事，并且停机时第二条纸带上也是那四个1。一台只要给出描述，就能做任何机器所做之事的机器。",

    'f"Universality has a price, and we can measure it.':
        "通用是有代价的，而且我们能测出来。<bookmark mark='a'/>对两状态的忙碌海狸，U大约比M慢{rows[0]['u_steps'] // rows[0]['m_steps']}倍。三个状态，大约{rows[1]['u_steps'] // rows[1]['m_steps']}倍。四个状态，大约{rows[2]['u_steps'] // rows[2]['m_steps']}倍。<bookmark mark='b'/>每模拟一步都要扫描描述，所以减速随M的大小增长。真正的通用机就是为了把这个代价降到很小而设计的，这个系列的很大一部分讲的就是怎么做到：第6部分的存储程序计算机，以及第13到第15部分的解释器、编译器和虚拟机。",

    "This is the idea that created software.":
        "正是这个想法创造了软件。<bookmark mark='a'/>在它之前，一项新任务就意味着一台新机器：一台算潮汐，一台算对数，一台算密码。<bookmark mark='b'/>在它之后，只要一台机器，每项任务一份描述。描述就是数据：它可以被存储、复制、发送，甚至可以由另一个程序计算出来。<bookmark mark='c'/>你手机里的处理器是一台通用机，每个应用都是一份描述。模拟器、Java虚拟机和Python解释器，是用软件写成的通用机，运行在用硅做成的通用机上。",

    # ------------------------------------------------------------------ Models
    "Chapter eight. Other machines, same power.":
        "第8章。别的机器，同样的能力。",

    "Church's answer to Hilbert looked nothing like a machine.":
        "丘奇对希尔伯特的回答，看起来一点也不像机器。<bookmark mark='a'/>他的λ演算只有三种表达式：变量；函数，λx点M，意思是把x映到M的函数；以及应用，M作用于N。<bookmark mark='b'/>还有一条计算规则，β归约：函数作用于参数，就变成它的函数体，并把参数代入变量。<bookmark mark='c'/>这里没有数。数要你自己造。数n就是把f作用于x共n次的函数：0一次也不作用，3作用三次。",

    'f"Addition is a function too.':
        "加法也是一个函数。PLUS接受m和n，返回这样一个数：先把f作用n次，再作用m次。<bookmark mark='a'/>现在只用归约来计算二加三。每一行都由上一行在高亮部分做一次β归约得到；这是最左、最外的选择，我们的归约器总是这样选。<bookmark mark='b'/>{n}步之后，再没有可以归约的了：λf x，f作用五次。五。乘法和乘方也是一样，只是步数多一些。丘奇证明了，数、序对、列表、递归，任何东西，都能只用函数搭出来。",

    "Here is a third definition, and the opening's pebbles come back.":
        "这是第三种定义，开场的石子又回来了。<bookmark mark='a'/>计数器机有几个装石子的碗，和一张编了号的指令清单，指令只有两种：往一个碗里放一颗石子；或者，如果一个碗不空，取出一颗石子并转到某条指令，如果它是空的，就转到另一条。<bookmark mark='b'/>这段五行的程序，先把1号碗里的石子全部移到0号碗，再把0号碗里的石子全部移到2号碗。它计算的是r0加r1。<bookmark mark='c'/>三加四：",

    "f'pebble by pebble,":
        "一颗一颗地，{len(hist) - 1}步，2号碗里有七颗。一个人按这些规则摆弄石子，只要碗、石子和耐心足够，就能算出图灵机能算的任何东西。明斯基证明了这一点。",

    'f"In fact two bowls are enough.':
        "事实上，两个碗就够了。<bookmark mark='a'/>诀窍是把所有计数器打包成一个数：2的r0次方，乘3的r1次方，乘5的r2次方。<bookmark mark='b'/>给r1加一，就是乘以3，用第二个碗当草稿就能做到；检查r1，就是问这个数能不能被3整除。<bookmark mark='c'/>我们写了一个编译器，能把任何程序变成双碗程序；那个加法器变成了{d['two_len']}条指令。在三加四上，大碗开始时有{say(r['godel_in'])}颗石子，结束时有{say(r['godel_out'])}颗，也就是5的7次方。三个碗用了{r['three_steps']}步。两个碗要{say(r['steps'])}步。能力相同；代价是指数级的。",

    "Even simpler. A row of cells, each black or white.":
        "还可以更简单。一排格子，每个是黑或白。每一拍，每个格子看看自己和左右两个邻居，按一张固定的八种情形的表改变颜色。<bookmark mark='a'/>这张表叫作规则110。从一个黑格子开始，把每一代画在上一代下面。<bookmark mark='b'/>结构出现了：三角形，还有在背景上爬行、相互碰撞的滑翔机。<bookmark mark='c'/>2004年，马修·库克证明，这些碰撞可以被安排来模拟任何图灵机。八种情形，别无其他，就是通用的。",

    "In two dimensions, John Conway's Game of Life:":
        "在二维，约翰·康威的生命游戏：一个活格子有两个或三个活邻居就继续活着，一个空格子恰好有三个活邻居就会诞生。<bookmark mark='a'/>这个图案是比尔·高斯珀的滑翔机枪，它永远不停地发射滑翔机。滑翔机流可以传递信号，碰撞可以做逻辑运算。生命游戏也是通用的。",

    "Machines with tapes; functions alone;":
        "带纸带的机器；只有函数；哥德尔和克莱尼研究的递归定义；装石子的碗；一排格子；一片格子。<bookmark mark='a'/>每一种都是独立提出的，每一种看起来都完全不同，而每一种都能模拟其余每一种。它们计算的函数完全相同。<bookmark mark='b'/>我们在第6部分搭建的计算机Pebble也是如此，你正用来看视频的电脑也是如此，只是它的内存有限。",

    # ------------------------------------------------------------------ Thesis
    "Chapter nine. The Church-Turing thesis.":
        "第9章。丘奇–图灵论题。",

    "Church and Turing had each given a precise definition":
        "丘奇和图灵各自给出了计算的精确定义。<bookmark mark='a'/>一边，是第1章那个直观的想法：一个职员按规则能做的事。另一边，是一个数学对象：图灵机能做的事。<bookmark mark='b'/>丘奇–图灵论题说，两者是一回事。凡是能用任何机械程序计算的，都能用图灵机计算。<bookmark mark='c'/>注意这是什么样的命题。它无法被证明，因为等号的一边不是数学。它断言的是：某个定义是对的。",

    "Three reasons. <bookmark mark='a'/> First, every attempt":
        "三个理由。<bookmark mark='a'/>第一，不同的人凭着不同的直觉，各自独立地尝试定义计算，每一次得到的都是完全相同的函数集合。<bookmark mark='b'/>第二，图灵的分析从一个正在计算的人实际做的事出发，一步一步，得到了他的机器。正是这一点说服了哥德尔，而他原本对丘奇的版本心存怀疑。<bookmark mark='c'/>第三，九十年过去了，经历了每一种编程语言和每一台造出来的计算机，没有任何东西算出过一个图灵机算不出的函数。<bookmark mark='d'/>哥德尔称图灵的定义精确，而且无可置疑地恰当。",

    "It is easy to read too much into it.":
        "人们很容易对它过度解读。<bookmark mark='a'/>它没有说速度：图灵机能算你电脑算的东西，只是可能慢得多。<bookmark mark='b'/>它没有说心智：它谈的是程序，是人可以照着做的步骤，而不是人所做的一切。<bookmark mark='c'/>它本身也没有说物理。每一个物理过程能否被图灵机模拟，是另一个问题。",

    "In fact there are three theses, and they get bolder.":
        "事实上有三个论题，一个比一个大胆。<bookmark mark='a'/>关于程序的丘奇–图灵论题，几乎被普遍接受。<bookmark mark='b'/>物理版本说，每一个物理过程都能被图灵机模拟。大多数物理学家相信它，但它是关于宇宙的一个未决的断言。<bookmark mark='c'/>扩展版本说得更多：每一台合理的机器，都能以至多多项式级的减速被模拟，就像我们测到的多纸带的平方代价那样。它是复杂性理论的基础。而它可能是错的。量子计算机可以用肖尔算法在多项式时间内分解大数，而没有人知道如何在普通机器上做到这一点。我们会在第53部分搭一台，用模拟的方式。<bookmark mark='d'/>眼下要紧的是：“可计算”已经成了一个精确的词。而一个词一旦精确，你就能对它涵盖的一切证明东西：包括有些东西根本不可计算。",

    # ------------------------------------------------------------------ Diagonal
    "Chapter ten. More problems than programs.":
        "第10章。问题比程序多。",

    "To compare problems with programs, we need to compare infinite sets":
        "要比较问题和程序，就要比较无限集合，工具来自格奥尔格·康托尔，19世纪70年代。两个集合一样大，如果它们的元素能一一配对，一个也不剩。<bookmark mark='a'/>自然数和偶数：把n和2n配对。所以偶数和自然数一样多。<bookmark mark='b'/>数对，因而分数：把它们排成网格，沿着对角线走，边走边编号。每个数对都得到一个编号。<bookmark mark='c'/>能像这样列出来，第一个、第二个、第三个，的集合，叫作可数集。",

    "Programs are countable.":
        "程序是可数的。<bookmark mark='a'/>每个程序，每份机器描述，都是有限的一串符号。把所有有限串列出来：先是空串，然后是长度为1的，再是长度为2的，按字典序，依此类推。每个串都会出现在列表的某个位置。<bookmark mark='b'/>所以机器也能列出来：M1、M2、M3，依此类推，按它们描述的顺序。<bookmark mark='c'/>这个列表增长得很快：两状态的机器大约有两万台，五状态的有六十多万亿台。但它仍是一个列表。",

    "Now a set that is not countable.":
        "现在看一个不可数的集合。<bookmark mark='a'/>假设有人递给你一张由0和1组成的无限序列的列表，s1、s2、s3，并声称它包含了所有这样的序列。<bookmark mark='b'/>看对角线：第一个序列的第一位，第二个序列的第二位，依此类推。<bookmark mark='c'/>现在造一个新序列d，把对角线上的每一位都翻转。<bookmark mark='d'/>d不是s1：它们在第一位不同。它不是s2：它们在第二位不同。它和第k个序列在第k位不同，所以它不在列表里的任何地方。<bookmark mark='e'/>任何列表都会漏掉一些东西。无限序列无法被列出：它们严格地比自然数多。",

    "Now connect the two.":
        "现在把两者联系起来。<bookmark mark='a'/>一个关于串的是非问题，比如“它是回文吗”，恰好就是一个由0和1组成的无限序列：对列表里的每个串，答案是“是”就写1，“否”就写0。空串，是。0，是。1，是。00，是。01，否。而每一个无限序列也都是某个问题。<bookmark mark='b'/>所以问题是不可数的，程序是可数的。问题严格地比程序多。<bookmark mark='c'/>大多数问题，在精确的意义上几乎所有问题，都不能被任何程序解决。但请注意：这个论证证明了它们存在，却一个也没有指名道姓。图灵指出了一个。而且那是一个你非常想解决的问题。",

    # ------------------------------------------------------------------ Halting
    "Chapter eleven. The halting problem.":
        "第11章。停机问题。",

    "Every programmer has wanted this tool.":
        "每个程序员都想要这样一个工具。你给它一个程序和一个输入，它告诉你这个程序最终会结束，还是会永远卡住。<bookmark mark='a'/>把它叫作H。它自己必须总会停下，而且总是对的。<bookmark mark='b'/>使程序停机的那些程序–输入对组成的集合，叫作HALT，而H就是它的判定器。",

    "Why not just run the program and see?":
        "为什么不直接运行程序看看？这是我们列表里一些真实的两状态机器，每台都在短输入上运行了一万步。<bookmark mark='a'/>数字表示机器在这么多步后停机了。问号表示我们停下时它还在运行。<bookmark mark='b'/>运行终究能确定每一个“停机”的答案。但问号是含糊的：它可能意味着永远运行下去，也可能意味着在第10001步停机。运行有限的时间，无论多久，都分辨不出这两者。<bookmark mark='c'/>运行给出的是HALT的识别器，而不是判定器。有没有比运行更聪明的办法，总能奏效？",

    "Turing's proof takes a few lines.":
        "图灵的证明只要几行。假设H存在。用它造一个新程序D。<bookmark mark='a'/>D接受一个程序p，然后问H：如果把p自己的描述作为输入交给p，p会停机吗？<bookmark mark='b'/>如果H说会，D就故意永远循环下去。如果H说不会，D就停机。H预言什么，D就偏偏反着做。<bookmark mark='c'/>现在把D自己的描述喂给D。D在D上会停机吗？<bookmark mark='d'/>如果它停机，那么H一定说了它会停机，于是D永远循环。如果它永远循环，那么H一定说了它会循环，于是D停机。<bookmark mark='e'/>两个答案都自相矛盾。唯一的出路是：H，那个完美的停机检查器，不可能存在。",

    "It is Cantor's diagonal again.":
        "这又是康托尔的对角线。<bookmark mark='a'/>画一张表：行是所有的机器，M1、M2，依此类推；列是它们的描述；每一格写着那台机器在那份描述上是否停机。<bookmark mark='b'/>对角线就是每台机器在它自己的描述上运行。<bookmark mark='c'/>D就是专门和对角线反着来的：Mi在自己的描述上停机的地方，D循环；Mi循环的地方，D停机。<bookmark mark='d'/>所以D的那一行和表中每一行都不同，就在对角线的位置上。D不在列表里。但列表包含了每一台机器，而如果H存在，D就会是一台机器。所以H不存在。",


    # ------------------------------------------------------------------ Reductions
    "Chapter twelve. Reductions.":
        "第12章。归约。",

    "One impossible problem gives many.":
        "一个不可能的问题，能引出许多个。假设你想证明某个问题B没有判定器。<bookmark mark='a'/>找一个程序，把任何一个停机问题，也就是一台机器加一个输入，变成一个关于B的问题，并且答案相同。<bookmark mark='b'/>那么，如果B有判定器，你就能把它们串起来：先变换，再判定。这就判定了停机，而这是不可能的。<bookmark mark='c'/>所以B也没有判定器。这叫作归约：停机问题归约到B。它是整个这套理论里用得最多的工具，第26部分就靠它运转。",

    "A first example. Is there a decider for the simpler question":
        "第一个例子。对一个更简单的问题，有没有判定器：M从空白纸带开始，会停机吗？<bookmark mark='a'/>给定任意的M和w，造一台新机器，M下标w。它先把w写到纸带上，倒回去，然后完全照M那样运行。造它是机械的：在M的规则表前面加几个新状态就行。<bookmark mark='b'/>M下标w在空白纸带上停机，恰好当且仅当M在w上停机。<bookmark mark='c'/>所以空白纸带的判定器就能判定停机。这样的判定器不存在。下一章我们会用到这个结论。",

    "The same trick spreads impossibility everywhere.":
        "同样的技巧把不可能性传播到各处。<bookmark mark='a'/>一台机器会不会写出一个1？把它改装成恰好在本该停机的时候写一个1。它是不是什么都不接受？两个程序算的是不是同一个东西？这个程序会不会除以零？它是不是完成这项工作的最短程序？<bookmark mark='b'/>每一个都有自己的、从停机问题出发的归约，没有一个有判定器。",

    "In 1953 Henry Rice proved the general law.":
        "1953年，亨利·莱斯证明了普遍的规律。<bookmark mark='a'/>程序所计算的偏函数的任何非平凡性质，都是不可判定的。非平凡，就是这个性质对某些可计算函数成立，对另一些不成立。<bookmark mark='b'/>关于文本的问题没问题：它包不包含while循环，是不是少于一百行。<bookmark mark='c'/>关于所计算函数的问题则不同：它是否对每个输入都停机？它每次停机时是否都返回零？我们会在第25部分证明莱斯定理。",

    "This is not only theory.":
        "这不只是理论。<bookmark mark='a'/>正因为如此，没有任何病毒扫描器能检测出所有病毒，弗雷德·科恩在1987年证明了这一点。正因为如此，每一个静态分析器和代码检查工具，要么漏掉一些错误，要么对一些正确的代码报错。正因为如此，编译器不能总找到最好的程序，测试能发现错误，却在一般情况下永远无法证明没有错误。<bookmark mark='b'/>工程师们与之共处的办法是：近似，限制程序能做的事，以及请人提供证明，第54部分就是这样验证软件的。",

    # ------------------------------------------------------------------ Beavers
    "Chapter thirteen. Busy beavers.":
        "第13章。忙碌海狸。",

    "Here is a problem that looks innocent.":
        "这是一个看起来人畜无害的问题。1962年，蒂博尔·拉多提出了一个游戏。<bookmark mark='a'/>取所有有n个状态、两种符号的图灵机。让每一台都从空白纸带开始。扔掉那些永不停机的。在剩下的机器里，找出停机前运行最久的那一台：把它的步数记作S(n)。<bookmark mark='b'/>n个状态的机器只有有限多台，所以S(n)是一个完全确定的数。达到它的机器，叫作忙碌海狸。",

    "For two states we can simply try them all.":
        "两个状态时，我们可以把它们全部试一遍。一共有20736台。<bookmark mark='a'/>让每一台都从空白纸带开始运行。这是会停机的那些，按它们走的步数分类。<bookmark mark='b'/>有9784台停机。最长的走6步，所以S(2)等于6。拉多亲手验证过，走了6步还在运行的机器都会永远运行下去。<bookmark mark='c'/>这是冠军，就是前面那台机器，6步写出四个1。",

    "With more states, the champions get stranger.":
        "状态再多，冠军就越来越古怪。<bookmark mark='a'/>三个状态的纪录是21步，由林申和拉多在1965年证明。<bookmark mark='b'/>四个状态是107步，艾伦·布雷迪在1983年找到，他还证明了没有更好的。<bookmark mark='c'/>1、6、21、107。而五个状态的答案，几十年里没有人知道。",

    'f"In 1990 Heiner Marxen and Jürgen Buntrock found a five-state machine:':
        "1990年，海纳·马克森和于尔根·布恩特罗克找到了一台五状态机器：就是这张表，十个条目。从空白纸带开始，它在47,176,870步后停机。<bookmark mark='r'/>我们在这里用编译过的代码，把这些步一步不落地跑了一遍。<bookmark mark='a'/>这是它的整个运行过程，压进了一张图：时间向下流，每一行大约是{say(info['every'])}步，纸带跨越{say(info['cells'])}个格子。<bookmark mark='b'/>2024年，一个名叫bbchallenge的网上协作项目证明了：没有任何会停机的五状态机器运行得更久，所以这就是S(5)。他们必须对每一台五状态机器证明：它要么在这四千七百多万步之内停机，要么可以证明永不停机，而整个证明都由计算机证明助手检查过。",

    "Zoom in on the first twelve hundred steps":
        "放大看最初的1200步，一格一格地看，就能看到机器在干活：一个读写头在一块不断增长的1上来回扫，图案几乎在重复，却又从不完全重复。这种近乎规则的样子，维持了四千七百多万步，然后被打破，这正是证明它如此困难的原因。",

    "Radó's real point was that S is not merely hard to compute.":
        "拉多真正的要点是：S不仅仅是难算。<bookmark mark='a'/>没有任何机器能计算它。<bookmark mark='b'/>假设有一台能。那么任取一台有n个状态的机器M。算出S(n)。让M在空白纸带上运行S(n)步。如果它停机了，它就停机。如果它还在运行，它就永远不会停机，因为没有任何会停机的n状态机器运行得比S(n)更久。<bookmark mark='c'/>这就判定了空白纸带停机问题，而上一章已经证明这是不可能的。<bookmark mark='d'/>事实上，S比计算机能计算的任何函数都增长得快：比指数快，比指数塔快，比什么都快。",

    # ------------------------------------------------------------------ Frontier
    "Chapter fourteen. Frontier: the edge of the knowable.": "第14章。前沿：可知的边缘。",
    "Chapter thirteen ended on the proof that the five-state busy beaver":
        "第13章结束在一个证明上：五状态的忙碌海狸是四千七百一十七万六千八百七十。机器永远不停机，而运行它又证明不了这一点，那该怎么证明？"
        "<bookmark mark='a'/>用一张证书：一个由格局组成的集合，它包含起始格局，在走一步之下封闭，而且不含任何停机格局。只要这样的集合存在，"
        "机器就永远被困在里面。这就是第2部分的不变量方法，用在了机器上。<bookmark mark='b'/>bbchallenge 合作项目造了一批判定器，去寻找各种形状"
        "的证书：一个会重复的格局；一个沿纸带平移后重复的格局；总是由有限几种片段拼成的纸带；以及最强大的一种，由有限自动机识别的纸带集合，"
        "第12部分会搭建它。<bookmark mark='c'/>大约一亿台五状态机器中，除了十三台，全都被这些判定器解决了，而这十三台零星的机器各自需要一个单独的"
        "论证。整个证明的每一步都由一个证明助手检查过，第54部分会讲到它。",
    "At six states, ordinary notation fails.":
        "到了六个状态，普通的记号就不够用了。<bookmark mark='a'/>高德纳的箭头可以往上爬：一个箭头是幂，十的三次方；两个箭头是幂塔，所以十双箭头三"
        "就是十的十的十次方。<bookmark mark='b'/>六状态的纪录，1964年是四百三十六步，1990年是一百三十亿，2010年是一个两万一千位的数。2022年，"
        "帕维尔·克罗皮茨找到了一台运行步数超过十五个十叠成的塔的机器。<bookmark mark='c'/>而在2025年6月，一位名叫 mxdys 的贡献者找到了一台，"
        "它的运行时间是一座十的塔，塔高本身是一座塔，那座塔的塔高又是一座塔：十双箭头十双箭头十双箭头八。永远没有人能运行它。",
    "BB(6) cannot be settled the way BB(5) was":
        "BB(6) 没法像 BB(5) 那样解决，原因就在于这样的机器。<bookmark mark='a'/>它叫反九头蛇：六个状态，缺一条会让它停机的转移，2024年6月由 "
        "mxdys 发现。<bookmark mark='b'/>我们在这里把它运行了一亿步。它没有停机，纸带长到了一万四千格。<bookmark mark='c'/>Racheline 破译了"
        "它在做什么。它保存两个数：h 从八开始，计数器 c 从零开始。每一轮，如果 h 是偶数，计数器加二；如果 h 是奇数，计数器减一；然后 h 增加它"
        "自己的一半，向下取整。机器恰好在计数器到达负一时停机。每一轮都比上一轮花更久，所以我们的一亿步只是大约二十轮。",
    "Simulating the rule instead of the machine":
        "不模拟机器，改为模拟这条规则，一百万轮只要半分钟。<bookmark mark='a'/>这是前十轮：八、十二、十八、二十七、四十。偶、偶、偶、奇。计数器"
        "在攀升。<bookmark mark='b'/>如果 h 有一半时间是偶数，计数器平均每轮会上升半步。所以把这个平均值减掉，画出剩下的部分。一百万轮里，"
        "这个余量像随机游走一样晃荡，待在公平硬币的游走通常不会越出的那条虚线带里。<bookmark mark='c'/>一百万轮之后，计数器接近五十万，h 是偶数的时间占百分之四十九点九五，而 h 本身已经长到五十八万五千位。只有在前方某处"
        "奇数来得如此频繁，把这段领先全部抹掉，反九头蛇才会停机。",
    "How likely is that? Pretend the parities are fair coin tosses":
        "这有多大可能？假装奇偶性是公平的抛硬币，求 q，也就是计数器有朝一日比现在低一的概率。<bookmark mark='a'/>要么第一次抛就让它立刻下降，"
        "要么它先升二，然后必须下降三次，每次的概率都是 q。所以 q 等于二分之一，加上二分之一乘以 q 的立方。<bookmark mark='b'/>这个三次方程可以"
        "因式分解，小于一的那个根是黄金比的倒数，零点六一八。<bookmark mark='c'/>计数器从 c 到达负一，必须下降 c 加一次：概率是 q 的 c 加一次方，"
        "在我们的一百万轮之后，约为十的负十万四千次方。<bookmark mark='d'/>反九头蛇几乎肯定永远不会停机。但奇偶性不是抛硬币，它们由算术决定。"
        "要证明它们表现得像硬币，属于和考拉兹猜想、库尔特·马勒1968年的二分之三问题同一类的问题，没有人知道怎么做。在有人做到之前，BB(6) 是未知的。",
    "Somewhere above six states, knowledge does not merely become hard":
        "在六个状态之上的某处，知识不只是变难，而是变得不可能。<bookmark mark='a'/>一台图灵机可以搜遍从集合论公理推出的每一个证明，一旦找到矛盾"
        "就停机。如果公理是一致的，它就永不停机，而哥德尔定理，第25部分会证明它，说这些公理证明不了这一点。所以它的忙碌海狸值永远无法被证明。"
        "<bookmark mark='b'/>2016年，亚当·耶迪迪亚和斯科特·阿伦森造出了这样一台机器，有七千九百一十个状态。此后越来越小：2023年七百四十五个，"
        "2024年六百三十六个，2025年四百三十二个，不过最新的构造还没有经过形式化验证。<bookmark mark='c'/>所以忙碌海狸函数到五为止是已知的，"
        "在六处未知，到432就不可知了。这条界线究竟落在哪里，是计算机科学与逻辑交界处的未解问题之一，也是这一部分习题集里的一道题。",
    # ------------------------------------------------------------------ Series
    "Chapter fifteen. What we will build.":
        "第15章。我们将要搭建什么。",

    "Here is what this part found.":
        "这一部分的发现是这些。<bookmark mark='a'/>计算就是在符号上遵守有限的规则，而把这句话说精确的每一种合理方式，给出的答案都一样。<bookmark mark='b'/>一台机器，只要给出描述，就能做任何机器所做的事。<bookmark mark='c'/>而有些问题，包括一个程序会不会停机，没有任何机器能回答。",

    "Now we build. This is the tower the series climbs.":
        "现在开始搭建。这是这个系列要攀登的塔。<bookmark mark='a'/>最底层是数学和逻辑，这一部分就站在这里，旁边是极限。<bookmark mark='b'/>第一幕用开关搭出一台计算机：逻辑门、算术、存储器、指令集。<bookmark mark='c'/>第二幕让它变快。<bookmark mark='d'/>第三幕教它语言。<bookmark mark='e'/>第四幕是算法。<bookmark mark='f'/>第五幕回到极限，并把它们变成密码学。<bookmark mark='g'/>第六幕让一台机器由许多程序共享，第七幕把许多机器连起来，<bookmark mark='h'/>第八幕和第九幕讲业界如何大规模地构建和运行软件，<bookmark mark='i'/>第十幕眺望前沿，并追问我们能否信任这一整套东西。<bookmark mark='j'/>第十一幕以研究的深度重新审视这些思想：谱图理论、学习理论、语义学、分布式计算、专用硬件，以及如何开展研究。",

    'f"The machine we build has a name:':
        "我们要搭的机器有个名字：Pebble，石子机，取自开场的那些石子。先预览一下。<bookmark mark='a'/>这是第1章的欧几里得算法，用Pebble自己的机器语言写成：载入两个数，然后在一个循环里做减法、比较和交换。<bookmark mark='b'/>程序运行在本系列的Pebble模拟器上。看寄存器：a0和a1存放两个数，t0是草稿。<bookmark mark='c'/>{d['steps']}条指令之后，a0里是{d['result']}：正是长方形给出的那个21。在第6部分，我们会用与非门搭出这台机器，原样不动，它也会原样运行这个程序。",

    "And one task will travel with us through every layer.":
        "还有一项任务会陪我们走过每一层。那项任务：数出三十本小说里的词，就是《人工智能，从零搭建》读的那三十本，列出最常见的二十个。<bookmark mark='a'/>每当某一部分改变了完成这项任务的速度或成本，它就在这本账上添一行，写上所需的时间：先是第6部分，在Pebble上一个门一个门地跑，然后是流水线、缓存和更多核心，编译器，更好的算法，数据库，网络，最后是集群和一张云账单。<bookmark mark='b'/>这本账会用数据回答一个问题：更好的硬件和更好的想法，哪个更重要？",

    "In practice, the ideas of this part are everywhere.":
        "在实践中，这一部分的思想无处不在。模拟器和虚拟机是软件中的通用机。每一个解释器都是一份描述加上一台运行它的机器。通用性会出现在没人计划过的地方，这是个安全问题，因为任何通用的东西，都能被用来运行没人想要的代码；我们会在第55部分回到这一点。而不可判定性，正是每一个检查程序的工具都只能近似的原因。",

    # ------------------------------------------------------------------ Outro
    "What we found in this part.":
        "这一部分我们发现了什么。欧几里得的规则，不需理解就能遵守，以及拉梅对它最坏情形的界。图灵机，在单带上用n平方步判定回文，在双带上用3n步。通用机，凭描述运行任何其他机器，代价可测。只用函数，几碗石子，一排格子，算的都是同样的东西。而在它们之外，是停机问题，以及一台五状态机器，它的四千七百多万步，全世界直到2024年才弄明白。",

    "Where this comes back.":
        "这些会在哪里再出现。通用机会变成第6部分的存储程序计算机、第15部分的解释器和第32部分的虚拟机监控器。不变量和不断缩小的量，是第2部分和第54部分的证明。图灵机的有限控制器，就是第5部分和第12部分的有限自动机。λ演算会变成第14部分的类型论。对角线方法和归约驱动着第25到第27部分。而扩展论题是复杂性理论的基础，也是量子计算机要检验的断言。",

    "Seven problems, with full solutions in the part's notes.":
        "七道习题，完整解答在本部分的笔记里。可以在任何一道上暂停。第六道是动手题：要你运行并修改这一部分用到的那台通用机。最后一道标了星号，"
        "是研究题，它的最后一步至今无人解决。",

    "Next time: proof and counting.":
        "下一次：证明与计数。这一部分用了证明，却没有说什么是证明。第2部分来补上：逻辑、归纳法、不变量，以及后面每一个界都要用到的计数。它从一个1880年卖出了几百万份的谜题开始：滑动方块，把14和15交换过来。能做到吗？一个不变量，一行就能回答。",

    "The books and papers this part follows are on screen":
        "这一部分依据的书和论文都在屏幕上，也在笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
