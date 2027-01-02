"""Chinese narration for cs4: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第4部分：算术"

CHAPTERS = {
    "Hook": "用完了的数",
    "Positional": "1. 作为数的位",
    "Clock": "2. 钟面上的整数",
    "Ripple": "3. 一位一位地相加",
    "Prefix": "4. 并行的进位",
    "Race": "5. 加法器赛跑",
    "Multiply": "6. 乘法",
    "Divide": "7. 除法，与一个著名的错误",
    "Alu": "8. Pebble 的算术逻辑单元",
    "Fixed": "9. 定点数",
    "Floats": "10. 浮点数",
    "Error": "11. 舍入误差",
    "Wilkinson": "12. 条件与稳定",
    "Formats": "13. IEEE 之外",
    "Functions": "14. 计算 sin、exp 和 log",
    "Frontier": "15. 前沿：算术的未解问题",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "In 1960 a great mathematician, Andrey Kolmogorov, told a seminar in Moscow that the way you multiply at school can't be beaten. People had been at it for thousands of years, after all.":
        "1960年，大数学家安德雷·柯尔莫哥洛夫在莫斯科的一个讨论班上说，学校里教的乘法不可能被超越。毕竟人们已经这样乘了几千年。<bookmark mark='a'/>听众里坐着一个二十三岁的学生，阿纳托利·卡拉楚巴。<bookmark mark='b'/>不到一周，他就带着一个更快的办法回来了。<bookmark mark='c'/>那么乘法究竟能有多快？直到2019年，人们才得到目前最好的答案。",
    # ------------------------------------------------------------------ the opening
    "Press the sine key on a calculator, and you get ten digits at once.":
        "在计算器上按一下正弦键，立刻得到十位数字。<bookmark mark='a'/>往里面看，没有三角形，也没有圆。<bookmark mark='b'/>也没有一张写着所有答案的清单。角度太多了，写不下。<bookmark mark='c'/>芯片会做的只有加、乘和移位。那正弦是从哪里来的？",
    # ------------------------------------------------------------------ the opening
    "You want to send a friend a hundred holiday photos.":
        "你想给朋友发一百张度假照片。<bookmark mark='a'/>你先把它们压小。仔细看会少一点细节，但朋友根本不会注意到，而且只用四分之一的时间就到了。<bookmark mark='b'/>一个大型神经网络有几十亿个数要来回搬运。<bookmark mark='c'/>在那里，你能扔掉多少细节而没有人发现？",
    # ------------------------------------------------------------------ the opening
    "Point a laser at the wall across the room. Your hand trembles, and the dot moves by a few millimetres.":
        "把激光笔对准房间那头的墙。手一抖，光点移动几毫米。<bookmark mark='a'/>现在对准月亮。还是同一只手，还是同样轻轻一抖。<bookmark mark='b'/>可这回光点跳了几百公里。<bookmark mark='c'/>没有人会怪那只手，换一支更好的激光笔也没用。有些问题会放大每一点晃动。怎么看出是哪些问题呢？",
    # ------------------------------------------------------------------ the opening
    "How heavy is a ship's captain? Weigh the ship with the captain on board, weigh it again without, and take one from the other.":
        "船长有多重？先称船长在船上时整艘船的重量，再称船长不在时的，然后相减。<bookmark mark='a'/>秤好极了，误差只有百万分之一。<bookmark mark='b'/>可船重五万吨，所以那就是上下五十公斤。<bookmark mark='c'/>两次称得都很出色，答案却一塌糊涂。计算机老是掉进这个陷阱。",
    # ------------------------------------------------------------------ the opening
    "How far away is the Moon? About three hundred and eighty-four thousand kilometres.":
        "月亮有多远？大约三十八万四千公里。<bookmark mark='a'/>一根头发有多粗？大约百分之七毫米。<bookmark mark='b'/>没有人会把月亮的距离精确到一根头发。你留下头几位数字，再说明它有多大。<bookmark mark='c'/>计算机也是这样量东西的。所以它的尺子一定非常奇怪。",
    # ------------------------------------------------------------------ the opening
    "A sandwich costs three pounds seventy-five. The till in the shop doesn't know what a fraction is.":
        "一个三明治三英镑七十五便士。店里的收银机并不知道分数是什么。<bookmark mark='a'/>它存的是三百七十五便士，一个普普通通的整数。<bookmark mark='b'/>只有打小票的时候，才把小数点加上去。<bookmark mark='c'/>大家约定好了它在哪里，所以谁也不用存它。靠这样一个约定能做很多事，直到你碰上一个放不下的数。",
    # ------------------------------------------------------------------ the opening
    "Think of a pocket knife whose tools all spring open at once, whatever you need.":
        "想象一把折叠刀，不管你要什么，所有工具都一起弹开。<bookmark mark='a'/>你要开瓶器，就用开瓶器，不理会刀刃、锯子和剪刀。<bookmark mark='b'/>这会是一把糟糕的刀。在芯片上，这却是合理的做法。<bookmark mark='c'/>每件工具都对每一对数字做自己的活，然后一个开关只放一个答案出来。",
    # ------------------------------------------------------------------ the opening
    "Of all the sums you learned at school, division is the odd one out. It's the only one where you have to guess.":
        "在学校学的算术里，除法最特别。只有它需要你猜。<bookmark mark='a'/>两百里有几个十三？你试一个数，乘一乘，有时还得擦掉重来。<bookmark mark='b'/>芯片可没工夫擦掉重来。所以设计者给了它一张“猜得准”的表。<bookmark mark='c'/>有一家公司弄错了其中几格，为此付出了一大笔钱。",
    # ------------------------------------------------------------------ the opening
    "Sixty-four tennis players, one trophy. That takes sixty-three matches, because every match knocks out one player.":
        "六十四名网球选手，一个奖杯。这要打六十三场，因为每场淘汰一个人。<bookmark mark='a'/>只有一块场地，就得一场接一场，打上整个夏天。<bookmark mark='b'/>但场地够多的话，大家同时开打，一半人回家。然后再走一半。<bookmark mark='c'/>六轮，结束。比赛场数是一样的。一大堆数能不能也这样加起来？",
    # ------------------------------------------------------------------ the opening
    "You can cross town on foot, by bus or by taxi.":
        "穿过城区可以走路、坐公交，或者打车。<bookmark mark='a'/>走路不要钱，要一个小时。打车十分钟，但要花钱。<bookmark mark='b'/>你不说一分钟值多少，谁也说不出哪个最好。<bookmark mark='c'/>现在我们有六种办法做加法，用来付账的是门。一分钟要多少钱？",
    # ------------------------------------------------------------------ the opening
    "There's a rumour about, and you want to know if it will reach the last house in the street.":
        "街上有个传言，你想知道它会不会传到最后一家。<bookmark mark='a'/>你可以等着看。<bookmark mark='b'/>也可以同时问每一家：你们是哪种人？有的会挑起传言。有的听到什么就传什么。还有的一个字也不说。<bookmark mark='c'/>现在，还没有人开口，你就能算出答案。快速加法器就是这样对付进位的。",
    # ------------------------------------------------------------------ the opening
    "Ten children stand in a row, and each one is given a single column of a long sum.":
        "十个孩子站成一排，每人分到一道长加法里的一列。<bookmark mark='a'/>每个人把自己的两个数字加起来，写下一位，再把进位悄悄告诉左边的孩子。<bookmark mark='b'/>没有一个孩子知道那两个数是多少，也不需要知道。结果照样正确。<bookmark mark='c'/>可是看看最左边的那个孩子。别人没有都说完，他就没法算完。",
    # ------------------------------------------------------------------ the opening
    "An old car has little wheels that count the miles. When it's brand new, they all say zero.":
        "一辆老汽车用几个小轮子记里程。全新的时候，它们都是零。<bookmark mark='a'/>现在把车倒着推一英里。轮子往回转，显示九万九千九百九十九。<bookmark mark='b'/>所以在这些轮子上，全是九就表示负一。往前开一英里，又回到零。<bookmark mark='c'/>哪儿都没有负号。计算机用的正是这一招。",
    # ------------------------------------------------------------------ the opening
    "How high can you count on your fingers? Ten, you might say.":
        "用手指头最多能数到几？你可能会说，十。<bookmark mark='a'/>但那样每根手指干的是同一件活，永远只值一。<bookmark mark='b'/>让第一根手指值一，第二根值二，第三根值四，然后是八，一路翻倍。<bookmark mark='c'/>现在，你的十根手指能数到一千零二十三。芯片用导线做的就是这件事。",
    # ------------------------------------------------------------------ the opening
    "As long as a number is neither too huge nor too tiny to store, rounding follows one simple rule.":
        "只要一个数不是大得或小得存不下，舍入就遵循一条简单的规则。<bookmark mark='a'/>你得到的是精确答案，乘以一加一个很小的误差。这个误差从不超过 u：单精度大约是一亿分之六，双精度大约是一亿亿分之一。<bookmark mark='b'/>所以每一步，相对于自己的答案，都非常精确。<bookmark mark='c'/>麻烦来自后面的步骤怎么对待这些误差，它有两种形式。<bookmark mark='d'/>把两个几乎相等的数相减，小误差会变成大误差。<bookmark mark='e'/>把很多很多数加起来，误差会越积越多。<bookmark mark='f'/>二十世纪六十年代，詹姆斯·威尔金森把对这些误差的全部研究，都建立在这一行式子上。",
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
    "Next time: memory and time. Every circuit so far forgets its answer the moment its inputs change. But feed a gate's output back into its own input, and it can remember. Part 5 builds memory out of that loop, and the clock that keeps everything in step. And we meet a strange thing that can happen when a circuit can't make up its mind.":
        "下一次：记忆与时间。到目前为止，每个电路的输入一变，它就忘了答案。但是把一个门的输出接回它自己的输入，它就能记住。第5部分用这个回路造出存储器，还有让一切步调一致的时钟。我们还会遇到一件怪事：电路拿不定主意的时候会发生什么。",
    # ------------------------------------------------------------------ the opening
    "There are seven problems, with full solutions in the notes. Pause on any of them. The sixth asks you to build something with our arithmetic library. The last one, with the star, is research: hunt for the inputs that are hardest to round, and ask how you'd know you had found them all.":
        "一共七道题，笔记里有完整解答。随时暂停。第六题请你用我们的算术库造点东西。最后一题带星号，是研究题：去搜寻最难舍入的输入，再问问自己，怎么知道已经全找到了。",
    # ------------------------------------------------------------------ the opening
    "You'll meet all of this again. In Part 6 this unit becomes the heart of our computer, and Part 7 adds the multiplier and the divider. The tree of carries comes back in Part 10, where thousands of processors add things up together. Overflow comes back as a way to break into programs. Huge multiplications drive the secret codes of Part 30. And rounding never goes away.":
        "这一切你都会再遇到。在第6部分，这个单元会成为我们计算机的心脏，第7部分再加上乘法器和除法器。进位的那棵树会在第10部分回来，那里有成千上万个处理器一起做加法。溢出会作为一种入侵程序的手段回来。巨大的乘法推动着第30部分的密码。而舍入，永远不会离开。",
    # ------------------------------------------------------------------ the opening
    "Why is it hard to round correctly?":
        "为什么正确舍入这么难？<bookmark mark='a'/>舍入就是问：真实的值离两个相邻浮点数中的哪一个更近？假设它几乎正好在正中间。那你就得算出比答案多得多的位数，才能分辨。从前印对数表的人很清楚这一点。这叫做“制表者的困境”。<bookmark mark='b'/>要多算多少位？对双精度，人们找到过一些例子，需要的位数超过它五十三位的两倍。<bookmark mark='c'/>一个叫 CORE-MATH 的项目现在提供正确舍入的函数：单精度的常用函数，和许多双精度的。截至2026年11月，它报告说有七个双精度函数已经进入了 Linux 上的标准 C 库。<bookmark mark='d'/>要对每个输入都有把握，还要快，仍然很难。这一部分的研究题，让你亲自去搜寻那些难缠的输入。",
    # ------------------------------------------------------------------ the opening
    "The theory went further than any library.":
        "理论走得比任何程序库都远。<bookmark mark='a'/>1960年，卡拉楚巴打破了平方。1971年，阿诺德·舍恩哈格和福尔克尔·施特拉森离 n log n 只差一丝，并猜测 n log n 就是真相。<bookmark mark='b'/>2019年，大卫·哈维和约里斯·范德胡芬达到了 n log n。他们的方法用到一千七百二十九维的傅里叶变换。<bookmark mark='c'/>别在家里试。有一种估计说，要等数字长到连它的长度在这个宇宙里都写不下，它才开始占上风。它的意义在于它证明了什么。<bookmark mark='d'/>n log n 是终点吗？没有人证明过。我们唯一确定的，是你总得把数字读一遍。有证据表明 n log n 无法超越，但它依赖一个猜想。",
    # ------------------------------------------------------------------ the opening
    "Neural networks made an unusual choice.":
        "神经网络作了一个不寻常的选择。<bookmark mark='a'/>谷歌的 bfloat16 表示大小用的位数和普通浮点数一样，都是八位，数字却只留七位。更早的十六位格式正相反：大小五位，数字十位。<bookmark mark='b'/>训练中，有些数比别的数小得多得多。范围够宽，小的数才不会消失成零。而许多网络并不在乎数字粗糙一点，虽然不是每一步都这么宽容。<bookmark mark='c'/>位数减半，也意味着每次去内存能搬两倍的数，而那通常才是瓶颈。乘法器也变小了。2022年，业界降到了八位，一种格式精度更高，一种范围更宽。",
    # ------------------------------------------------------------------ the opening
    "The gap between one float and the next has a name: an ulp, a unit in the last place.":
        "一个浮点数到下一个浮点数的间隔有个名字：ulp，末位单位。<bookmark mark='a'/>在三十二位里，一上面的间隔大约是一千万分之一。二上面是它的两倍，依此类推。用间隔除以数本身，就得到这条锯齿线，上下不会超过两倍。所以大的浮点数和小的浮点数，相对于自己的大小来说，精度差不多。<bookmark mark='b'/>一上面的那个间隔叫机器精度。把任何数舍入到最近的浮点数，相对误差最多是它的一半。我们把这一半叫做 u。用六十四位，就有大约十六位十进制数字。<bookmark mark='c'/>有件事会让你吃惊。到了一千六百多万以上，三十二位浮点数的间隔是二。奇数干脆不见了。一千六百七十七万七千二百一十七，会被舍入成它下面的那个偶数。",
    # ------------------------------------------------------------------ the opening
    "In the early days every company had its own way of storing fractions. In 1985 a standard led by William Kahan put an end to that.":
        "早年间，每家公司都有自己存分数的办法。1985年，由威廉·卡汉主导的一个标准结束了这种局面。<bookmark mark='a'/>一个数的存法，和科学家的写法一样，只不过是二进制的：一个符号，几位数字，还有一个二的幂。<bookmark mark='b'/>在三十二个比特里，符号占一位，幂占八位，数字占二十三位。<bookmark mark='c'/>这是零点一。真正存下来的数是零点一，零零零，零零零，一四九，后面还有。它是离十分之一最近的浮点数，但它不是十分之一。<bookmark mark='d'/>有两个巧妙的窍门。在二进制里，普通数的第一位总是一，所以不用存。而幂在存的时候会加上一个固定的量，叫做偏置。这样，把两个正浮点数当成整数来比大小，顺序也是对的。",
    # ------------------------------------------------------------------ the opening
    "Our circuits only know whole numbers, but they can hold fractions, if we agree on something first.":
        "我们的电路只认得整数，但只要先约定好一件事，它们也能存分数。<bookmark mark='a'/>比如说，小数点永远在右起第四位。左边各位值负八、四、二和一。右边是二分之一、四分之一、八分之一和十六分之一。<bookmark mark='b'/>所以这八个比特表示五点六二五。对电路来说它就是九十，除以十六是我们心里做的。<bookmark mark='c'/>这种布局叫 Q4.4。加减什么都不用改。乘法要改：乘积大了十六倍，所以得缩回来，还要决定怎么舍入。小数点不花一点存储，但总得有人照看它。",
    # ------------------------------------------------------------------ the opening
    "How does an adder tell which number is smaller?":
        "加法器怎么看出哪个数更小？<bookmark mark='a'/>它做减法，再看看发生了什么。对无符号数，a 减 b 需要借位，就恰好说明 a 小于 b，而借位表现为少了一个进位。对有符号数，看结果的符号，但如果溢出了，就把它翻过来。<bookmark mark='b'/>负三减二是负五。符号说是负的，所以负三更小。再看负八减一。本该是负九，四位里放不下，于是绕到了正七。符号说是正的，但溢出标志亮着，所以翻过来，答案就对了。<bookmark mark='c'/>忘了翻这一下，是个经典的错误。它一直运行得很好，直到数字变大。",
    # ------------------------------------------------------------------ the opening
    "In 1994 a mathematician in Virginia, Thomas Nicely, was adding up a long series on his new Intel Pentium, and the sums came out wrong.":
        "1994年，弗吉尼亚的数学家托马斯·奈斯利在他新买的英特尔奔腾上累加一个很长的级数，结果不对。<bookmark mark='a'/>原因就是那张表。它有一千零六十六格，其中上边缘的五格写着零，而本该是二。有人以为那里永远走不到。<bookmark mark='b'/>最有名的那个例子，结果应该是一点三三三八二。奔腾说是一点三三三七三。第四位小数就错了。<bookmark mark='c'/>我们可以对自己的表做同样的事。在五列里，把随机除法到过的最高的格子清空，然后做两百万次除法。现在将近百分之一的结果是错的，因为这么大的错误，后面的数字再也补不回来。英特尔的坏格子大约每九十亿次随机除法才碰上一次，所以测试没有发现。英特尔先是说大多数用户永远不会注意到。后来它更换了芯片，付出了四亿七千五百万美元。",
    # ------------------------------------------------------------------ the opening
    "In 1958 three people found that idea independently, in New York, Illinois and London: Sweeney, Robertson and Tocher. Their initials gave it its name, SRT.":
        "1958年，纽约、伊利诺伊和伦敦的三个人各自独立地找到了这个想法：斯威尼、罗伯逊和托彻。他们姓氏的首字母成了它的名字：SRT。<bookmark mark='a'/>用四进制，这样每一步得出答案的两个比特。还允许负的数字：负二、负一、零、一或二。<bookmark mark='b'/>这样做的好处在这里。对每个数字，画出它应付得了的余数范围。这些范围是重叠的。所以在边界附近，两个不同的数字都行，要是猜得高了一点，后面的数字会把它纠正过来。<bookmark mark='c'/>也就是说，硬件不必知道精确的余数就能做选择。看几个高位，就能在一张小表里查出数字。与此同时，真正的减法以进位保留的形式进行，不用等任何进位。",
    # ------------------------------------------------------------------ the opening
    "Here is why that can be quick.":
        "为什么可以很快？原因在这里。<bookmark mark='a'/>取一列，或者连着的一整块。一边有进位进来，另一边可能有进位出去。一个块对它只能做三件事：拦住它，传下去，或者自己发起一个。所以不管多长的块，用 g 和 p 两个比特就能描述。<bookmark mark='b'/>把两块挨着放，就得到一个更大的块。这个公式给出它的 g 和 p。<bookmark mark='c'/>如果要接三块，先接哪两块都没关系。这个性质叫做结合律。<bookmark mark='d'/>它是一切的关键。它意味着我们不必沿着街一家一家地走。可以先把邻居两两合并，再把一对对合并，像一棵树那样，步数只按对数增长。",
    # ------------------------------------------------------------------ the opening
    "To break the chain, look at what one column does with a carry, before the carry arrives.":
        "要打断这条链，就看看一列在进位到来之前，打算怎么对待它。<bookmark mark='a'/>如果两位都是一，不管怎样它都会送出一个进位。它挑起传言：我们说它“生成”。如果只有一位是一，进来什么它就传什么：它“传播”。如果两位都是零，它什么也不说：它“消除”。<bookmark mark='b'/>这只取决于这一列自己的两位。所以每一列过一个门延迟就知道自己的字母，而且大家同时知道。<bookmark mark='c'/>写成符号，g 是 a 与 b，p 是 a 异或 b。g 成立，或者 p 成立又有进位进来，就有进位出去。剩下的事，就是从这些字母快速算出每一个进位。",
    # ------------------------------------------------------------------ the opening
    "The clock has an edge, and crossing it is called overflow.":
        "钟面有一条边界，越过它就叫溢出。<bookmark mark='a'/>在有符号的四位算术里，五加四越过七，落在负七上。<bookmark mark='b'/>加法器不知道你指的是有符号数还是无符号数，所以两种麻烦它都盯着。无符号的很简单：最高位掉出来一个进位。有符号的要微妙些。进入最高位的进位和离开最高位的进位不一样，结果就错了，而且只有这时才错。也就是两个正数得出负数，或者两个负数得出正数的时候。一个异或门就能发现。<bookmark mark='c'/>接下来怎么办，各种语言意见不一。在 C 里，什么都可能发生。Java 和 Go 就绕过去。Rust 在调试版本里会停下程序，而 Python 的整数干脆变长。直到今天，溢出仍然不断造成安全漏洞。",
    # ------------------------------------------------------------------ the opening
    "Look at the number two thousand and twenty-six. It means two thousands, no hundreds, two tens and six ones. Each place is worth ten times the one to its right.":
        "看看二千零二十六这个数。它是两个千，零个百，两个十，六个一。每一位都是右边一位的十倍。<bookmark mark='a'/>但十没有什么特别的。在二进制里，每一位是右边一位的两倍。这样每个数字不是零就是一，我们叫它一个比特。<bookmark mark='b'/>二千零二十六要用十一个比特。有一位值一千零二十四，有一位值五百一十二，依此类推。<bookmark mark='c'/>把写着一的那些位加起来，就又得到这个数。<bookmark mark='d'/>n 个比特有二的 n 次方种样子，所以可以从零数到二的 n 次方减一。莱布尼茨在1679年想通了这一点。他觉得这太优雅了，甚至从中看到了创世：万物出自一和无。",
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
    "In December 2014, YouTube announced":
        "2014年12月，YouTube 宣布，一个音乐视频的观看次数，超过了原来计数器的设计上限。<bookmark mark='a'/>原计数器使用有符号三十二位整数，最大值是二的三十一次方减一，约二十一亿四千七百多万。<bookmark mark='b'/>再加一，这种计数器不会继续增大，而会回绕成负二十一亿。动画演示的是有符号二的补码计数器；YouTube 在达到这个里程碑前就已升级为六十四位，足够用很久。",
    "In May 2015 the Federal Aviation Administration told airlines to switch their Boeing 787s off and on again, regularly. <bookmark mark='a'/> Each of the plane's electrical generators was run by a control unit. The FAA reported that an internal counter could overflow after two hundred and forty-eight days of continuous power, putting the units into failsafe mode. <bookmark mark='b'/> To see the scale, imagine a signed thirty-two-bit counter ticking in hundredths of a second: its limit is two hundred and forty-eight point five five days. That is an illustrative model; the directive does not specify the actual width or units. Units powered up together could shut down together, causing loss of electrical power.":
        "2015年5月，美国联邦航空管理局要求航空公司定期把波音787断电再通电。<bookmark mark='a'/>飞机的每台发电机都由一个控制单元管理。指令报告，连续通电二百四十八天后，内部计数器可能溢出，使控制单元进入故障保护模式。<bookmark mark='b'/>为了理解这个量级，设想一个有符号三十二位计数器，每百分之一秒走一格：它的上限约为二百四十八点五五天。这只是示意模型，指令没有说明实际计数器的位宽或单位。一起通电的单元可能一起关断，造成电力丧失。",
    "In Python or JavaScript, ask for zero point one plus zero point two. <bookmark mark='a'/> The answer is not zero point three. It is zero point three, then fifteen zeros, then a four. Python says so, JavaScript says so: these expressions use binary64 floating point. Other formats can round differently. None of them is broken.":
        "在 Python 或 JavaScript 里，计算零点一加零点二。<bookmark mark='a'/>答案不是零点三，而是零点三，接着十五个零，再接一个四。Python 如此，JavaScript 也如此：这些表达式使用 binary64 浮点算术。其他格式可能舍入出不同结果。它们都没有坏。",
    "All three stories have one cause.":
        "三个故事有同一个原因：机器只有有限个位。<bookmark mark='a'/>所以它的整数不会无穷无尽：它们住在一个钟面上，越过顶端就会绕回底部。<bookmark mark='b'/>它的实数也不是连续统，而是一把稀疏的尺子，靠近零处刻得密，远处刻得疏，每个答案都被舍入到最近的刻度。<bookmark mark='c'/>这一部分在这些事实之上搭建 Pebble 的算术：在门允许的范围内尽可能快地做加、乘、除的电路，以及本系列此后每一次计算都要依赖的数的格式，还有它们会怎样咬人。",
    "This is Part 4 of Computer Science, Built.":
        "这是《计算机科学，从零搭建》的第4部分。第3部分给了我们门，这一部分教它们算术。<bookmark mark='a'/>这一部分的内容：二进制与补码，让同一个加法器同时服务有符号数和无符号数的技巧。行波进位加法器，以及让加法变成对数时间的美妙想法：把进位看作并行前缀。由加法器组成的树做乘法，除法，以及芯片史上最昂贵的一张表。Pebble 的算术逻辑单元，搭好并验证。然后是浮点数：不均匀的尺子、舍入、误差如何增长，一个根会四散飞开的多项式，机器学习所用的新格式，以及芯片怎样计算正弦。",

    # ------------------------------------------------------------------ Positional
    "Chapter one. Bits as numbers.": "第1章。作为数的位。",
    "Two thousand and twenty-six means two thousands, no hundreds, two tens and six ones. A digit's value depends on its place, and each place is worth ten times the one to its right. <bookmark mark='a'/> Nothing about this needs ten. In base two each place is worth twice the one to its right, and each digit is a zero or a one: a bit. <bookmark mark='b'/> Two thousand and twenty-six is eleven bits: the places worth one thousand and twenty-four, five hundred and twelve, and so on, wherever there is a one. <bookmark mark='c'/> Add those up, and you get the number back. <bookmark mark='d'/> With n bits there are two to the n patterns, so they can count from zero to two to the n minus one; and a positive integer N needs about log base two of N bits. Gottfried Leibniz worked all of this out in 1679, and thought it so elegant that he saw creation in it: everything from one and nothing.":
        "二千零二十六的意思是两个千、零个百、两个十、六个一。数字的价值取决于位置，每一位是右边一位的十倍。<bookmark mark='a'/>这里没有什么非得用十不可。二进制里，每一位是右边的两倍，每个数字是零或一：一个位。<bookmark mark='b'/>二千零二十六需要十一位：一千零二十四、五百一十二，依此类推，有一的位置就取那一项。<bookmark mark='c'/>加起来，就得到原来的数。<bookmark mark='d'/>n 位有二的 n 次方种模式，可以从零数到二的 n 次方减一；正整数 N 所需的位数约为以二为底的 N 的对数。莱布尼茨在1679年就研究了这些，觉得它如此优美，甚至从中看到了创世：万物来自一与无。",
    "Why two, and not ten? Because of noise. <bookmark mark='a'/> A wire's voltage is never exactly what it should be: neighbouring wires, heat and the supply all jiggle it. With two levels, a zero and a one, our drawing gives each a band half the supply range wide. Part 3's inverter restores a noisy level. <bookmark mark='b'/> With ten levels, each band is only a tenth of the range, and the same noise can carry a three into a four. Distinguishing ten levels needs nine decision boundaries. Multilevel circuits can restore signals too, but their smaller noise margins make the job harder. Binary buys robustness by using more wires.":
        "为什么用二，不用十？因为噪声。<bookmark mark='a'/>导线电压从来不会恰好等于目标值：邻近导线、热和电源都会让它抖动。只有零和一两个电平时，图中每个电平占一半的电源电压范围。第3部分的反相器会把有噪声的电平恢复。<bookmark mark='b'/>十个电平时，每个带宽只有十分之一，同样的噪声就可能把三推成四。区分十个电平需要九条判决边界。多电平电路也能恢复信号，但更小的噪声裕量让它更难。二进制用更多导线换取稳健。",
    "To go the other way, from a decimal number to its bits":
        "反过来，从十进制数得到它的各位，只要不断减半。<bookmark mark='a'/>两千零二十六是偶数，所以最低位是零；它的一半是一千零一十三，是奇数，所以下一位是一；就这样一直到零。<bookmark mark='b'/>把余数从下往上读，就得到从高到低的各位。<bookmark mark='c'/>它之所以成立，是因为把二进制数减半就是把每一位右移一位，余数就是从末端掉出去的那一位。每一个打印数字的程序，无论用什么进制，都是这个循环。",
    "Long strings of bits are hard for people to read":
        "长长的一串位让人很难读，所以我们用十六进制来写。<bookmark mark='a'/>十六是二的四次方，所以从右边数起每四位一组，恰好是一个十六进制数字：从零到九，再用 a 到 f 表示十到十五。<bookmark mark='b'/>两千零二十六写成十六进制是 7、E、A。<bookmark mark='c'/>转换只是把位重新分组，完全不用算术。这就是为什么内存地址、网页上的颜色和机器码都用十六进制书写。第6部分里 Pebble 的指令也会这样写。",

    # ------------------------------------------------------------------ Clock
    "Chapter two. Integers on a clock.": "第2章。钟面上的整数。",
    "Four bits make sixteen patterns.":
        "四个位组成十六种组合。<bookmark mark='a'/>把它们排在一个钟面上，零在顶端，顺时针数到十五。加法就是转动指针：加五，就走五格。<bookmark mark='b'/>十三加五越过十五，绕回到二。十八放不进四个位，所以硬件保留的是十八减十六。<bookmark mark='c'/>丢掉的那个十六，就是从最高位出去的进位。这就是模 2 的 n 次方的算术，钟面上的整数，这一部分的每个加法器计算的都是它：这是对寄存器里装着什么最诚实的描述。",
    "Now the trick that every computer uses for negative numbers. <bookmark mark='a'/> Keep the clock, and relabel patterns eight through fifteen: fifteen is one step before zero, so call it minus one; fourteen is minus two; down to eight, which becomes minus eight. <bookmark mark='b'/> Thirteen is now minus three, and turning five clicks still lands on two. Minus three plus five is two. Nothing changed but the labels: the same bits, and the same adder, serve signed and unsigned numbers. <bookmark mark='c'/> In formulas, the top bit counts as minus two to the n minus one instead of plus, and so it doubles as the sign. One, one, zero, one is minus eight plus four plus one: minus three. This is two's complement, proposed by John von Neumann in 1945, and it won because the hardware gets it for free.":
        "现在看计算机表示负数的技巧。<bookmark mark='a'/>保留钟面，把八到十五这些模式改名：十五在零的前一格，就叫负一；十四叫负二；一直到八，叫负八。<bookmark mark='b'/>十三现在是负三，再走五格仍然到二。负三加五等于二。只有标签变了：同样的位、同一个加法器，既能处理有符号数，也能处理无符号数。<bookmark mark='c'/>写成公式，最高位的权重从正的二的 n 减一次方变成负的，所以它也充当符号位。一一零一就是负八加四加一：负三。这是二的补码，冯·诺伊曼在1945年提出；它胜出，是因为硬件可以直接复用。",
    "How do you negate a number?":
        "怎样求一个数的相反数？<bookmark mark='a'/>任何 x 加上它按位取反的结果，每一位都是一：这正是负一的模式。所以负 x 等于 x 取反再加一。<bookmark mark='b'/>六是零零零零零一一零；取反，加一，就得到负六。一百也一样。<bookmark mark='c'/>要把一个数从四位扩展到八位，就把符号位复制到新的位置上：一一零一是负三，一一一一一一零一也是，因为新的负一百二十八和多出来的那些一，加起来正好是原来的负八。<bookmark mark='d'/>有一个怪现象：最负的那个数没有正的搭档。在八位里对负一百二十八取相反数，得到的还是负一百二十八。",
    "The clock has an edge, and crossing it is overflow.":
        "钟面有一道边，越过它就是溢出。<bookmark mark='a'/>在有符号的四位算术里，五加四越过七，落到了负七。<bookmark mark='b'/>加法器无从知道你指的是有符号还是无符号，所以它把两种麻烦都报告出来。对无符号数，溢出就是最高位的进位输出。对有符号数则微妙一些：当且仅当进入最高位的进位和从最高位出去的进位不同时，结果是错的，这发生在两个正数得到负数、或两个负数得到正数的时候。一个异或门就能检测出来。<bookmark mark='c'/>各种语言对怎么处理意见不一。在 C 语言里，有符号溢出是未定义行为，编译器假定它从不发生来做优化；Java 和 Go 绕着钟面回转；Rust 在调试版本里会报错退出；Python 的整数则干脆一直变大。整数溢出至今仍是源源不断的安全漏洞的根源。",

    # ------------------------------------------------------------------ Ripple
    "Chapter three. Adding, one bit at a time.": "第3章。一位一位地相加。",
    "Adding binary numbers works exactly like the method from school":
        "二进制加法和学校里教的方法完全一样，只是要记的东西更少。<bookmark mark='a'/>十一加六：从右边开始。一加零是一。一加一是二，二进制写作一零：写零，进一。零加一再加进位又是二：写零，进一。一加零再加进位：写零，进一，最后这个进位成了新的最高位。十七。<bookmark mark='b'/>每一列做的都是同一件小事：进来三个位，两个数字和一个进位；出去两个位，一个和、一个给下一列的进位。把这件事用门搭一次，复制 n 遍，就能做加法了。",
    "Start with two bits.":
        "从两个位开始。<bookmark mark='a'/>它们的和是一个两位数：低位在恰好有一个输入为一时为一，是异或；高位，也就是进位，在两个都为一时为一，是与。这就是半加器。<bookmark mark='b'/>一个和式中间的列有三个输入：两个数字，和来自右边的进位。和的那一位是三者的异或：其中有奇数个为一时它为一。进位输出在至少两个为一时为一：这是第3部分的多数函数。<bookmark mark='c'/>用门来搭：一个半加器加 a 和 b，第二个加上进位输入，一个或门把两个可能的进位合在一起，它们不可能同时为一。五个门。这就是全加器，计算机算术的原子。",
    "Now copy the full adder, once per bit, and chain them. <bookmark mark='a'/> Bit zero on the right takes a carry in; each adder's carry out becomes the next one's carry in; the last carry out is the top bit of the answer, or, in a register of fixed width, unsigned overflow. <bookmark mark='b'/> This is the ripple-carry adder: n full adders, five n gates. <bookmark mark='c'/> And the same carry chain can subtract. Since minus b is not b plus one, a minus b is a plus not b plus one: put an exclusive-or on each b input to invert it, and feed a one into the carry. One circuit, two operations, signed or unsigned.":
        "现在把全加器复制，每一位一个，串起来。<bookmark mark='a'/>最右边的第零位接收输入进位；每个加法器的输出进位成为下一位的输入；最后的输出进位是答案额外的最高位，若寄存器宽度固定，它表示无符号溢出。<bookmark mark='b'/>这就是行波进位加法器：n 个全加器，五 n 个门。<bookmark mark='c'/>同一条进位链也能做减法。负 b 是 b 按位取反再加一，所以 a 减 b 等于 a 加上取反的 b 再加一：在每个 b 输入上加异或门来控制取反，并把输入进位置一。一个电路，两种运算，有符号无符号都适用。",
    "Why is the chain right? By induction, as in Part 2.":
        "为什么这条链是对的？用归纳法，就像第2部分那样。<bookmark mark='a'/>命题是：前 k 个加法器之后，k 个和位加上从它们出去的进位（权为 2 的 k 次方），等于 a 和 b 的低 k 位之和，再加上进位输入。<bookmark mark='b'/>k 等于零时没有位，进位就是进位输入。<bookmark mark='c'/>归纳步骤：再多一个全加器，它所做的正是它的真值表所说的：三个输入之和等于它的和位加上两倍的进位输出。把它乘以 2 的 k 次方，加到关于 k 的命题上：旧的进位项消去，关于 k 加一的命题就出现了。<bookmark mark='d'/>当 k 等于 n 时，它说的是加法器的输出恰好是 a 加 b 加进位输入。对 2 的 2n 加 1 次方个输入中的每一个都正确，而我们从未需要逐一去试。",
    "There is a catch, and it is time.":
        "这里有一个问题，那就是时间。<bookmark mark='a'/>给零一一一一一一一加一。第零位产生一个进位；第一位在那个进位到达之前无法知道自己的和；然后它又为第二位产生一个进位，依此类推。<bookmark mark='b'/>一个门一个门地模拟，每个门耗时一个单位，和位从右到左一个接一个地稳定下来，彼此相隔两个门延迟。<bookmark mark='c'/>最坏情况随宽度同步增长：2n 加 1 个门延迟。六十四位时是一百二十九个，而第3部分的时钟预算只给处理器每个周期大约二十五个。行波进位加法器正确、小巧，但慢得多。下一章讲的是怎样打断这条链。",

    # ------------------------------------------------------------------ Prefix
    "Chapter four. Carries in parallel.": "第4章。并行的进位。",
    "To break the chain, look at what one column does with a carry":
        "要打断这条链，就在知道进位是什么之前，先看看一列会怎样对待进位。<bookmark mark='a'/>如果它的两个位都是一，不管进来什么，它都送出一个进位：它“生成”。如果恰好一个位是一，进来的进位会直接出去：它“传递”。如果两个都是零，就没有进位离开：它“消除”。<bookmark mark='b'/>这三种情形只取决于这一列自己的两个位，所以每一列在一个门延迟后就同时知道了自己的字母。<bookmark mark='c'/>用符号写：g 是 a 与 b，p 是 a 异或 b，进位输出是 g 或者 p 与进位输入，和位是 p 异或进位输入。快速加法的整个问题，现在变成了从这些字母快速算出每一个进位。",
    "One idea is to unroll the recurrence. <bookmark mark='a'/> The carry into position one is g zero, or p zero and the carry in. Substitute that into the next one, and the next. <bookmark mark='b'/> The carry into position four reads like a sentence: a carry arrives if some position generated one and every position after it propagated it. <bookmark mark='c'/> In principle every carry is now two levels of gates, an and of p's and a g, then an or. In practice including the incoming carry, carry n has n plus one terms with up to n plus one inputs each, and gates with dozens of inputs are slow. Real carry-lookahead adders use this for groups of four bits, then treat each group as one big position and do it again. That repetition is the real idea, and it has a beautiful algebra.":
        "一个办法是展开递推。<bookmark mark='a'/>第一位的进位是 g 零，或 p 零与输入进位。把它代入下一位，再下一位。<bookmark mark='b'/>第四位的进位读起来像一句话：某个位置产生了进位，并且后面每一位都传播它，进位就能到达。<bookmark mark='c'/>原则上，每个进位只需两级门，先把 p 和 g 相与，再相或。实际算上输入进位，第 n 位的表达式有 n 加一项，每项最多有 n 加一个输入；几十输入的门很慢。真正的先行进位加法器先把它用于四位一组，再把每组当成一个大位置，重复这个过程。这个重复才是关键，它有漂亮的代数结构。",
    "Here is the algebra.":
        "代数是这样的。<bookmark mark='a'/>把一列，或任意一块连续的列，看成一个函数：从进来的进位映到出去的进位。这样的函数只有三种：消除把一切都送到零，传递是恒等映射，生成把一切都送到一。每一块都是其中之一，由它的一对值 g 和 p 描述。<bookmark mark='b'/>把高的一块接在低的一块之后，就是复合它们的函数，组合后的一对值是 g 加 p 乘 g 撇，以及 p 乘 p 撇。<bookmark mark='c'/>函数复合总是满足结合律，所以这个运算也满足：三块无论怎样组合，得到的都是同一对值。<bookmark mark='d'/>这一个事实就是关键。它意味着进位是前缀组合，就像累计和；而满足结合律的运算的累计和，可以用一棵树而不是一条链来计算，深度是对数级的。",
    "Draw the sixteen positions as columns":
        "把十六个位置画成列，第零位在右边，凡是有两块合并的地方画一个点。<bookmark mark='a'/>行波加法器是一条链：第一位吸收第零位，然后第二位吸收它，依此类推，每层一次合并，十五层深。<bookmark mark='b'/>十五次合并，是最少的，也是最慢的。",
    "In 1973 Peter Kogge and Harold Stone":
        "1973年，彼得·科格和哈罗德·斯通发表了最快的排法。<bookmark mark='a'/>第一层，每个位置与右边一格的邻居合并；第二层，与右边两格的位置合并；然后四格，然后八格。四层之后，每个位置都持有它以下所有位置的组合：全部十六个进位，只用以二为底 n 的对数层。<bookmark mark='b'/>代价是规模，四十九次合并，以及布线：那些长长的斜线，正是真实的 Kogge-Stone 加法器难以布局的原因。",
    "Richard Brent and H. T. Kung":
        "理查德·布伦特和孔祥重在1982年找到了节俭的排法。<bookmark mark='a'/>向上建一棵二叉树，两两合并，再把两对合并，直到最顶端的位置持有整个和；然后把部分结果沿树送回下面，填补中间的位置。<bookmark mark='b'/>二十六次合并，不到行波的两倍，七层：大约两倍的 log n。同样的上扫与下扫，就是第10部分的并行扫描，它在图形处理器上做求和、排序和分配。",
    "The oldest is Jack Sklansky's":
        "最古老的是杰克·斯克兰斯基在1960年提出的，它就是分治法。<bookmark mark='a'/>分别解决低半部分和高半部分，然后让低半部分的顶端结果扇出到高半部分的每一个位置，在每一半内部也这样做。四层，和 Kogge-Stone 一样快，三十二次合并。<bookmark mark='b'/>但有一个值除了自己的输出，还得驱动八个门，而扇出是要花时间的。每一个真实的加法器，都是这三者之间的折中。",
    "Side by side, for sixteen positions.":
        "把十六个位置的情形并排放在一起。<bookmark mark='a'/>行波链最小、最深。Kogge-Stone 最浅、最大，扇出为二，但有一大片长导线。Brent-Kung 几乎和行波一样小，深度是 Kogge-Stone 的两倍。Sklansky 又浅又小，但扇出达到九。<bookmark mark='b'/>还有一条定理说你不能样样都要：马克·斯尼尔在1986年证明，任何前缀网络的规模加深度至少是 2n 减 2。真实芯片的设计者使用混合结构，Han-Carlson、Ladner-Fischer 等等，针对每种工艺的导线和门来调整。",

    # ------------------------------------------------------------------ Race
    "Chapter five. The adders, raced.": "第5章。加法器赛跑。",
    "Before the prefix trees, engineers found cheaper ways to stop waiting.":
        "在前缀树之前，工程师们找到了更便宜的办法来少等一会儿。<bookmark mark='a'/>把加法器分成若干块。除了第一块，每一块都把自己的位加两次，一次假设进来的进位是零，一次假设是一，两者同时进行。<bookmark mark='b'/>当真正的进位终于到达时，已经没有什么要加的了：它只是在两个现成的答案之间选择，每块一个多路选择器。<bookmark mark='c'/>让块逐渐变大，一位、两位、三位，使每一块内部的行波，恰好在选择链到达它的时候完成。用 k 块覆盖 n 位，k 大约是 2n 的平方根，延迟按 n 的平方根增长。这就是1962年的进位选择加法器，代价是大部分工作做了两遍。",
    "A second trick is cheaper still. <bookmark mark='a'/> Keep ripple blocks of four bits, but give each one a bypass. If every bit in a block propagates, which one and gate detects straight from the inputs, a multiplexer passes the block's carry-in straight to its carry-out, skipping the ripple inside. <bookmark mark='b'/> This adder holds a lesson about timing. Count the longest path through its gates, and at thirty-two bits it is eighty-one deep, worse than the ripple adder. But simulate it, with every gate taking one unit of time, on chosen carry patterns and random inputs: the largest delay observed is twenty-nine. Sampling is not a proof of the maximum. <bookmark mark='c'/> The long path is false: whenever a carry would ripple through a block, that block was generating or killing its own carry anyway. Timing tools that only count gates overestimate such circuits, and a whole subfield, false-path analysis, exists to find them.":
        "第二个技巧更省。<bookmark mark='a'/>保留四位行波块，但给每块一条旁路。如果块内每一位都传播进位，一个与门就能直接从输入检测出来，多路选择器把块的输入进位直接传到输出，跳过内部行波。<bookmark mark='b'/>这个加法器给出一个时序教训。数门之间最长的路径，三十二位时有八十一个门，比行波还差。但让每个门耗时一个单位，在选定的进位模式和随机输入上模拟，观察到的最大延迟是二十九。采样不能证明真正的最大值。<bookmark mark='c'/>那条长路径是假路径：当进位似乎要在一块里逐位行波时，该块其实已经自行产生或截断了进位。只数门的时序工具会高估这种电路，假路径分析这个领域就是为此而生。",
    "Now race them.":
        "现在让它们赛跑。这里的每个加法器都是本系列硬件库中的网表，在八位时对每一个输入、在直到六十四位时对数千个精选输入与 Python 的整数核对过，然后一个门一个门地计时。<bookmark mark='a'/>左边是延迟对宽度。行波加法器沿直线攀升；进位跳跃和进位选择像平方根那样弯曲；三种前缀加法器几乎不升高，宽度每翻一番只多一两个门延迟。<bookmark mark='b'/>右边是账单。行波加法器最便宜，Kogge-Stone 按 n log n 增长，在六十四位时代价超过三倍，进位选择为它重复的工作付出了代价。Brent-Kung 比行波多花一半，快五倍。",
    "At sixty-four bits, the numbers side by side.":
        "六十四位时，把数字并排放在一起。<bookmark mark='a'/>行波加法器：三百二十个门，一百二十九个延迟。Kogge-Stone：大约一千个门，十五个延迟，用三倍半的门换来快将近九倍。<bookmark mark='b'/>这种交易，用面积换时间，是本系列每一章硬件内容的主题。真实的处理器每次都这样做：它们的加法器是针对导线长度调整过的前缀树，在一个时钟周期的一小部分内就能加完六十四位。Pebble 的算术单元将采用 Kogge-Stone。",

    # ------------------------------------------------------------------ Multiply
    "Chapter six. Multiplication.": "第6章。乘法。",
    "Multiplication in binary is the schoolbook method":
        "二进制乘法就是去掉了乘法表的课本方法。<bookmark mark='a'/>要算十一乘十三，从右边起依次看十三的每一位。每一位是零或一，所以每一行要么什么都没有，要么就是十一本身，再多左移一位。<bookmark mark='b'/>把这些行加起来，就是一百四十三。<bookmark mark='c'/>用门来实现，每行的每个数字是 a 的一位与 b 的一位相与，所以这些行总共要 n 的平方个与门，同时完成，只需一个门延迟。其余的工作就是把 n 个数加起来，问题又是：能多快？",
    "The obvious circuit adds the rows one at a time. <bookmark mark='a'/> Each row of the array is an adder that takes the running sum from the row above, adds the next partial product, and passes the result down. <bookmark mark='b'/> It is regular and easy to lay out on a chip, which is why early multipliers looked like this. But the carries ripple along each row and the sums ripple down the rows, and the delay grows in step with n: for our sixteen-bit circuit, we observed eighty-eight gate delays in the test vectors. A processor that wanted to multiply in one cycle needed a better idea.":
        "最直观的电路逐行相加。<bookmark mark='a'/>阵列中的每一行都是一个加法器，接收上一行的累加结果，加上下一行部分积，再向下传。<bookmark mark='b'/>它规则，容易在芯片上布局，所以早期乘法器都长这样。但进位沿行传播，和沿列向下传，延迟随 n 增长：我们的十六位电路在测试向量中观察到八十八个门延迟。想在一个周期里完成乘法，就需要更好的办法。",
    "The better idea is to stop adding, in the usual sense.":
        "更好的主意是：停止通常意义上的相加。<bookmark mark='a'/>拿三个数。在每一列放一个全加器，全部并排，各自把本列的三个位加起来。<bookmark mark='b'/>每个全加器产生一个和位，留在本列，和一个进位位，它属于左边一列。把所有的和收集成一个数，把所有的进位收集成另一个数。<bookmark mark='c'/>三个数变成了总和相同的两个数，只用了一个全加器的延迟，不管数有多宽，因为没有任何进位跑到别处去。这就是进位保留加法，这样使用的全加器叫作三到二压缩器。",
    "In 1964 Chris Wallace put this to work":
        "1964年，克里斯·华莱士把它一次用在了所有的部分积上。<bookmark mark='a'/>把八乘八乘法的每个部分积位画成所在列中的一个点：六十四个点，中间堆了八层高。<bookmark mark='b'/>在每一列里，把点三个一组，每组送进一个全加器：一个点留下，一个点左移。每一列都缩到原来高度的大约三分之二，同时进行。八变成六，再变成四，再变成三，再变成二。<bookmark mark='c'/>剩下两行，第4章的一个快速前缀加法器完成剩下的工作。因为每一级都按常数比例降低高度，级数按 n 的对数增长。<bookmark mark='d'/>十六位时，这棵树需要六级、二十八个门延迟，而阵列需要八十八个。路易吉·达达在1965年的改进，每一级只压缩到恰好需要的程度，在同样深度下省下门。",
    "One more trick halves the work before it starts.":
        "还有一个技巧，在开始之前就把工作减半。<bookmark mark='a'/>安德鲁·布斯在1951年注意到，乘数里连续的一，比如这里连着的三个一，可以写成一个大的二的幂减去一个小的。现代的形式每次读乘数的两位，外加一位重叠，把每一对变成从负二到二的一个数字。<bookmark mark='b'/>一百一十八变成二乘六十四，减十六，加二乘四，减二。<bookmark mark='c'/>每个数字选出一个部分积：零、正负 a，或正负 2a，只需移位和取反。进入树的行数减半，而且由于这种编码把最高位当作符号，补码数相乘不需要任何修正就是对的。大多数快速乘法器都用它，采用奥维尔·麦克索利在1961年描述的基四形式。",
    "Measured in our netlists.":
        "在我们的网表中测量。<bookmark mark='a'/>阵列乘法器的延迟沿直线攀升；两种树则缓慢上升，像 log n。<bookmark mark='b'/>十六位时，达达树比阵列快三倍半，门只多了大约百分之十六，也比华莱士树少。现代处理器里的乘法器是经过布斯编码的树，底部接一个前缀加法器：六十四位要三四个周期，并且流水化，使每个周期都能开始一次新的乘法。",

    # ------------------------------------------------------------------ Divide
    "Chapter seven. Division, and a famous bug.": "第7章。除法，与一个著名的错误。",
    "Division is the hard one":
        "除法是最难的，因为每一位都取决于前一位留下的余数。<bookmark mark='a'/>二进制的课本方法：移入二百的下一位，试着减去十三。如果够减，商位为一，差成为新的余数。如果不够，商位为零，恢复原来的余数。<bookmark mark='b'/>八步之后得到十五，余五。<bookmark mark='c'/>每次减法得到一个商位，而每次减法都要等上一次，所以六十四位的除法要做六十四次。跳过恢复，改为在下一步把除数加回去，能省一点；这叫不恢复余数除法。要更快，就必须每一步产生不止一位，这需要一个更聪明的想法。",
    "In 1958 Dura Sweeney at IBM":
        "1958年，IBM 的杜拉·斯威尼、伊利诺伊大学的詹姆斯·罗伯逊和伦敦的基思·托克，各自独立地想到了这个主意，用它做的除法以他们的姓氏首字母命名：SRT。<bookmark mark='a'/>在基四下工作，这样每一步产生两位商，并允许负的数字：每个商数字是负二、负一、零、一或二之一。余数保持在除数的三分之二以内。<bookmark mark='b'/>这样做的好处是：对每个数字，画出它能处理、又不让下一个余数离开这条带的余数范围。这些范围是重叠的。在边界附近，两个数字都对，无论选哪个，后面的数字都会自动修正。<bookmark mark='c'/>所以硬件做选择时从不需要精确的余数。余数的几个高位，加上除数的几个高位，就足以在一张小表里查出这个数字，而完整的减法以进位保留的形式进行，不必等待任何进位。",
    "Here is that table, built for this video":
        "这就是那张表，为这个视频构造，形状和真实的基四除法器一样。<bookmark mark='a'/>横轴是除数，从一到二；纵轴是四倍余数的估计值。每个小格按它所存的商数字着色，每个数字都对格中的每一点检查过：无论格内的真实值是多少，这个数字都能让下一个余数保持在范围内。<bookmark mark='b'/>这些阶梯，就是上一张图中的重叠，在二维中的样子。<bookmark mark='c'/>让四十万次随机除法通过它，会出现一件引人注目的事：靠近上下边缘的数百个格子，从来没有被访问过。除法的结果精确到最后一位。而那些从未被访问的格子，正是问题藏身的地方。",
    "In 1994 Thomas Nicely":
        "1994年，弗吉尼亚州的数学家托马斯·奈斯利在一台新的英特尔奔腾机上累加孪生素数的倒数，结果算错了。<bookmark mark='a'/>原因就在那张表。英特尔的除法器使用基四 SRT，表中有一千零六十六个条目，其中位于上边缘的五个本应是二，却存成了零：它们被认为是不可达的。<bookmark mark='b'/>最著名的例子：四百一十九万五千八百三十五除以三百一十四万五千七百二十七，等于一点三三三八二；奔腾给出一点三三三七三，在小数点后第四位就错了。<bookmark mark='c'/>我们可以对自己的表做同样的事。在五列里，把随机除法曾经访问过的最高格子清空，运行两百万次除法。现在差不多每一百次就有一次出错，有的错得很厉害，因为一个错误的数字把余数抛出了那条带，后面的任何数字都拉不回来。英特尔的那些格子大约每九十亿次随机除法才碰到一次，所以它的测试没有发现。英特尔起初说大多数用户永远不会注意到，后来还是更换了芯片，花了四亿七千五百万美元。从那以后，芯片的算术都要用机器证明其正确性，第54部分会讲到。",
    "There is a completely different way to divide: do not.":
        "还有一种完全不同的除法：不除。先算出 d 的倒数，再乘。<bookmark mark='a'/>为了求一除以 d，对函数“一除以 y 减 d”使用牛顿法。这个迭代只需要乘法：y 乘以括号里二减 d 乘 y。<bookmark mark='b'/>它的误差每一步都平方。如果误差是百分之一，下一步大约是万分之一。<bookmark mark='c'/>从一张小表里读出一个粗略的初值，看着正确的位数每一步大致翻一番。五步之后，一除以一点七就精确到完整的双精度。<bookmark mark='d'/>每一步要在我们刚搭好的快速乘法器上做两次乘法。罗伯特·戈德施密特的变体把分子和分母同时乘以相同的因子，并行进行，浮点运算单元就用这些方法做除法和开平方。",

    # ------------------------------------------------------------------ Alu
    "Chapter eight. Pebble's ALU.": "第8章。Pebble 的算术逻辑单元。",
    "Pebble's processor will need one unit that does all of its arithmetic and logic, the ALU. Here are the operations its instruction set asks for. <bookmark mark='a'/> An adder, which also subtracts by inverting b and setting the carry in. A logic unit, which is just one and, one or and one exclusive-or per bit. A barrel shifter, from Part 3, extended to shift right as well, filling with zeros or with copies of the sign bit. And comparisons, which reuse the adder's flags with a little extra logic, as we will see. <bookmark mark='b'/> All of them compute at once, on every instruction, and a four-bit operation code selects which answer leaves, through a multiplexer on every output bit. Two flags come out too: whether the result is zero, which branches will test, and whether a signed add overflowed. <bookmark mark='c'/> Ten operations in all, exactly the ones Pebble's emulator implements.":
        "Pebble 的处理器需要一个单元来做全部算术和逻辑运算，也就是 ALU。这里是指令集要求的运算。<bookmark mark='a'/>一个加法器，也能通过把 b 取反、输入进位置一来做减法。一个逻辑单元，每位只有与、或、异或各一个。一个来自第3部分的桶形移位器，扩展为也能右移，用零或符号位副本填充。比较则复用加法器的标志，再加少量逻辑。<bookmark mark='b'/>每条指令都让它们同时计算，四位操作码通过每个输出位上的多路选择器，选出要送出的答案。还有两个标志：结果是否为零，供分支测试；有符号加法是否溢出。<bookmark mark='c'/>一共十种操作，恰好就是 Pebble 模拟器实现的那些。",
    "How does an adder compare?":
        "加法器怎样做比较？<bookmark mark='a'/>对无符号数，a 小于 b 当且仅当 a 减 b 需要借位，而在补码减法里，借位表现为进位输出为零。对有符号数，看 a 减 b 的符号，但要用溢出位来修正。<bookmark mark='b'/>负三减二是负五：符号为一，没有溢出，所以负三更小。负八减一应该是负九，放不进四位；它绕回到正七，符号为零，但溢出标志置位了，把符号翻转一下就得到正确答案。<bookmark mark='c'/>弄错这一点是手写汇编里的经典错误：靠差的符号来比较，在数变大之前一直管用。",
    "This ALU exists, as a netlist in the series' library. <bookmark mark='a'/> The eight-bit version was checked on every one of its six hundred and fifty-five thousand cases: every pair of operands, for all ten operations. The thirty-two-bit version was checked on twenty thousand inputs, random ones and worst-case carries and borrows, against exactly what Pebble's emulator computes. <bookmark mark='b'/> With a ripple adder inside, the thirty-two-bit ALU has about sixteen hundred gates and its largest observed delay in these tests is seventy-eight. With Kogge-Stone, about three hundred gates more, the observed delay is twenty-nine. <bookmark mark='c'/> The fast adder costs a fifth more gates and makes the whole unit almost three times faster, because addition was the slowest thing in it. Rewritten in NAND gates alone, it is about four and a half thousand of them. In Part 6 this circuit becomes the heart of Pebble.":
        "这个 ALU 已经以网表形式存在于系列的库里。<bookmark mark='a'/>八位版本检查了全部六十五万多种情况：每对操作数、全部十种运算。三十二位版本在两万个输入上检查，包括随机输入和最坏进位借位模式，与 Pebble 模拟器的语义逐一比对。<bookmark mark='b'/>内部使用行波加法器时，三十二位 ALU 约有一千六百个门，这些测试中观察到的最大延迟是七十八。换用 Kogge-Stone，多约三百个门，观察到的延迟为二十九。<bookmark mark='c'/>快速加法器多花约五分之一的门，让整个单元在这些测试中快了近三倍，因为加法原本最慢。全部改写成与非门，约有四千五百个。第6部分里，这个电路会成为 Pebble 的心脏。",

    # ------------------------------------------------------------------ Fixed
    "Chapter nine. Fixed point.": "第9章。定点数。",
    "The integer hardware we have built can hold fractions, with one agreement. <bookmark mark='a'/> Decide that the binary point sits in a fixed place, say four bits from the right. The places to its left are worth minus eight, four, two and one in signed two's complement; to its right, a half, a quarter, an eighth and a sixteenth. <bookmark mark='b'/> Then these eight bits mean five point six two five, which is the integer ninety divided by sixteen. <bookmark mark='c'/> This is signed Q four point four, counting the sign among the four integer bits. Conventions differ, so state yours. Addition and subtraction use the same integer circuits, with a chosen overflow policy. Multiplication needs a wide integer product, rescaled by sixteen, with explicit rounding and overflow rules. The scale is an agreement; it does not remove the need to manage precision.":
        "已经搭好的整数硬件，只需一个约定就能表示分数。<bookmark mark='a'/>约定二进制小数点固定在右数第四位。用有符号二的补码时，左边各位的权重是负八、四、二、一；右边是一半、四分之一、八分之一和十六分之一。<bookmark mark='b'/>这八个位因此表示五点六二五，也就是整数九十除以十六。<bookmark mark='c'/>这叫有符号 Q 四点四，把符号位算在四个整数位里。约定有不同版本，所以必须说明。加减法复用整数电路，并明确溢出策略。乘法需要较宽的整数乘积，再按十六缩放，同时规定舍入和溢出处理。缩放只是约定，精度仍要管理。",
    "Money makes the representation choice visible. <bookmark mark='a'/> In Python binary64, zero point one plus zero point two differs from the stored zero point three. An explicit loop adding a tenth ten times falls just below one. Python's built-in sum can do better, so here we show the loop itself. <bookmark mark='b'/> Counted as integers, in cents, every sum is exact. <bookmark mark='c'/> The root cause is that one tenth has no finite expansion in binary, just as one third has none in decimal: it is zero point zero, then zero zero one one, repeating forever, and any format with finitely many bits must round it. So financial software keeps money in integer cents, or in decimal types, and writes down exactly how and when to round.":
        "钱让表示方式的选择变得很直观。<bookmark mark='a'/>在 Python 的 binary64 中，零点一加零点二，与存储的零点三不同。用显式循环把零点一加十次，结果略小于一。Python 内置的 sum 可以做得更好，所以这里直接展示循环。<bookmark mark='b'/>用整数分计数，每次相加就是精确的。<bookmark mark='c'/>根本原因是十分之一没有有限的二进制展开，正如三分之一没有有限的十进制展开：它是零点零，接着零零一一无限重复，有限位格式必须舍入。因此金融软件常用整数分或十进制类型，并明确写下何时舍入、怎样舍入。",
    "What fixed point cannot do is range. <bookmark mark='a'/> Science deals with numbers from the mass of an electron, about ten to the minus thirty kilograms, to the mass of the Sun, about ten to the thirty. <bookmark mark='b'/> A thirty-two-bit fixed-point number with sixteen bits on each side of the point covers nine decades, from about one sixty-thousandth to about thirty thousand, with the same absolute spacing everywhere: superb near thirty thousand and useless near zero. Classic Doom did its geometry in exactly this format, and signal processors and embedded chips still live in it. <bookmark mark='c'/> To cover all of science you would need two hundred bits. Instead, let the point float: store the digits and, separately, where the point goes. A thirty-two-bit floating-point number has a normal range spanning seventy-six decades with about seven significant digits. Subnormals extend it towards zero with less precision. That is the next chapter.":
        "定点数不擅长的是范围。<bookmark mark='a'/>科学处理从电子质量，约十的负三十次方千克，到太阳质量，约十的三十次方。<bookmark mark='b'/>三十二位定点数，小数点两边各十六位，能覆盖九个数量级：约六万分之一到三万，绝对间距处处一样，接近三万时很有用，接近零时就不够。经典 Doom 用这种格式做几何，信号处理器和嵌入式芯片今天仍在使用。<bookmark mark='c'/>要覆盖这样的科学尺度，定点数需要约两百位。不如让小数点浮动：分开存数字与小数点位置。三十二位浮点数的规格化范围跨七十六个数量级，约有七位有效数字；非规格化数继续向零延伸，但精度下降。下一章就讲它。",

    # ------------------------------------------------------------------ Floats
    "Chapter ten. Floating point.": "第10章。浮点数。",
    "In 1985 the IEEE published a standard, led by William Kahan of Berkeley, that ended a decade of every company doing floating point its own way. <bookmark mark='a'/> A number is stored like scientific notation, in binary: a sign, an exponent and a fraction. For normal numbers, the value is plus or minus one point f, times two to the power e minus a bias. <bookmark mark='b'/> In thirty-two bits: one bit of sign, eight of exponent, twenty-three of fraction. <bookmark mark='c'/> Here is zero point one. Its exponent field says two to the minus four; its fraction says one point six, nearly. The number actually stored is zero point one, zero zero zero, zero zero zero, one four nine and more: the closest float to a tenth, but not a tenth. <bookmark mark='d'/> Two tricks make the format efficient. The leading one of a normalized number is always one, so it is not stored, buying a free bit. And the exponent is stored with a bias, so that comparing nonnegative finite floats as unsigned bit patterns gives the right order; NaNs are excluded.":
        "1985年，IEEE 发布了由伯克利的威廉·卡汉推动的标准，结束了各家公司各用一套浮点规则的时代。<bookmark mark='a'/>存储方式像二进制科学计数法：符号、指数和小数。对规格化数，值是正负一点 f，乘二的 e 减偏置次方。<bookmark mark='b'/>三十二位中，一位符号、八位指数、二十三位小数。<bookmark mark='c'/>这里是零点一。指数表示二的负四次方，小数部分约为一点六。实际存储的是零点一后面接许多位的近似值，是最近的浮点数，却不是精确的十分之一。<bookmark mark='d'/>两个技巧提高效率。规格化数开头的一总是一，不必存，白赚一位。指数加偏置后，非负有限浮点数的无符号位模式就与数值同序；NaN 不在此列。",
    "To see the shape of this ruler":
        "为了看清这把尺子的形状，把格式缩小到所有的值都能放进屏幕。<bookmark mark='a'/>六个位：一位符号、三位指数和两位小数。这是它所有的正有限值。<bookmark mark='b'/>在一和二之间有四个，相隔四分之一。在二和四之间又有四个，相隔二分之一；在四和八之间又有四个，相隔一。每个二的幂开始一个新的区段，刻度数相同，间隔加倍。这把尺子在相对意义上是均匀的，在绝对意义上是对数的。<bookmark mark='c'/>在零附近，一条特殊的规则接手。当指数字段全为零时，隐藏的首位一变成零，数值均匀地一直延续到零。这些就是次正规数。",
    "The gap between a float and the next one up is called an ulp, a unit in the last place. <bookmark mark='a'/> In thirty-two-bit floats, the ulp of one is two to the minus twenty-three, about one ten-millionth; between two and four it is twice that, and so on. Divide the ulp by the number itself, and you get a sawtooth that never leaves a factor of two: normal floats, large or small, have approximately the same relative precision. <bookmark mark='b'/> Two to the minus twenty-three is the format's machine epsilon. Half of it, called u, bounds the relative error of rounding any real number to the nearest float, provided we stay in the normal range and avoid overflow. For sixty-four-bit doubles, epsilon is about two times ten to the minus sixteen: sixteen decimal digits. <bookmark mark='c'/> One consequence surprises people. Above two to the twenty-four, sixteen million, a thirty-two-bit float's ulp is two, and the odd integers are simply gone: sixteen million, seven hundred and seventy-seven thousand, two hundred and seventeen rounds to the even number below it.":
        "一个浮点数与下一个更大浮点数之间的间距，叫 ulp，最后一位的单位。<bookmark mark='a'/>三十二位浮点数中，一的 ulp 是二的负二十三次方，约千万分之一；二到四之间翻倍，依此类推。把 ulp 除以数本身，得到一个只在两倍范围内变化的锯齿：大小不同的规格化数，具有近似相同的相对精度。<bookmark mark='b'/>二的负二十三次方是机器 epsilon。它的一半叫 u，在规格化范围内且不溢出时，约束舍入到最近浮点数的相对误差。六十四位双精度的 epsilon 约为二乘十的负十六次方，也就是约十六位十进制数字。<bookmark mark='c'/>一个结果很容易让人吃惊：超过二的二十四次方后，三十二位浮点数的 ulp 是二，奇数就消失了。一千六百七十七万七千二百一十七，会舍入到下面的偶数。",
    "The two extreme exponent patterns are reserved. <bookmark mark='a'/> An exponent of all zeros, with a zero fraction, is zero, and since the sign bit is separate there are two zeros, plus and minus, which compare equal but remember which side they came from. With a non-zero fraction, it is a subnormal. <bookmark mark='b'/> An exponent of all ones with a zero fraction is infinity, the honest answer to one over zero or to a result too large to hold; with any other fraction it is NaN, not a number, the answer to zero over zero or the square root of minus one. NaNs flow through any later arithmetic, so an error is never silently replaced by a plausible number. <bookmark mark='c'/> A NaN is the only value that is not equal to itself, which is how programs test for one. And the subnormals buy a guarantee that sounds obvious but fails without them: for finite operands, x minus y is zero only when x equals y. Kahan fought for this gradual underflow against fierce opposition, because it cost hardware. The standard is a large part of why he received the Turing Award in 1989.":
        "两个极端的指数模式被保留。<bookmark mark='a'/>指数全零、小数全零时是零。符号位独立，所以有正零和负零，比较时相等，却保留方向信息。小数非零时就是非规格化数。<bookmark mark='b'/>指数全一、小数为零时是无穷，表示一除以零或过大的结果；其他小数模式表示 NaN，也就是非数，来自零除以零、负一的平方根等无效运算。NaN 会沿后续算术传播，避免错误被悄悄换成可信的数。<bookmark mark='c'/>NaN 是唯一不等于自身的浮点值，程序可以据此检测它。非规格化数还保证一件看似显然、缺了它们却会失败的事：对有限操作数，x 减 y 为零，当且仅当 x 等于 y。卡汉顶着强烈反对争取这种渐进下溢，因为它增加硬件成本。这份标准是他1989年获得图灵奖的重要原因。",
    "The heart of the standard is one sentence.":
        "这个标准的核心是一句话。<bookmark mark='a'/>加、减、乘、除或开平方的结果，必须是精确的数学答案，再舍入一次到最近的浮点数。硬件内部可以用任何方法，额外的位、SRT 除法器、牛顿迭代，但输出的结果必须如同精确计算过一样。<bookmark mark='b'/>在一把只有两位小数的尺子上，真实结果被舍入到最近的刻度。<bookmark mark='c'/>当它恰好落在正中间时，它去往末位为零的那个邻居，这样平局在平均意义上不会向上漂移。<bookmark mark='d'/>正是这条规则让误差分析成为可能：每次运算都是精确的，只差一次舍入，相对误差不超过 u。下一章讲的是许多这样的小误差相遇时会发生什么。",

    # ------------------------------------------------------------------ Error
    "Chapter eleven. Rounding error.": "第11章。舍入误差。",
    "Away from overflow and underflow, the rounding rule gives a simple relative-error model. <bookmark mark='a'/> The computed result is the exact result times one plus delta, where delta is at most u in size: about six parts in a hundred million for single precision, about one in ten million billion for double. <bookmark mark='b'/> So every single operation is very accurate, relative to its own answer. Trouble only comes from what later operations do with those errors, and it comes in two main forms. Subtracting two nearly equal numbers turns small relative errors into huge ones. And adding up very many numbers lets errors pile up. James Wilkinson built the whole of numerical analysis on this model in the 1960s.":
        "避开溢出和下溢，舍入规则给出一个简单的相对误差模型。<bookmark mark='a'/>计算结果等于精确结果乘一加 delta，delta 的绝对值至多为 u：单精度约一亿分之六，双精度约千万亿分之一。<bookmark mark='b'/>所以每次运算相对自身结果都很精确。危险来自后续运算如何处理这些误差，主要有两种：相近数相减会把小的相对误差放大；大量数相加会让误差积累。威尔金森在二十世纪六十年代用这个模型发展了数值分析。",
    "Here is cancellation, in a function that should be harmless. <bookmark mark='a'/> One minus cos x, over x squared, tends to one half as x goes to zero. <bookmark mark='b'/> Compute it as written, in double precision, for smaller and smaller x. Down to a ten-thousandth it is fine. Then it wobbles, and at ten to the minus eight it collapses to zero. <bookmark mark='c'/> The reason: cos x is very close to one, so one minus cos x subtracts two numbers whose leading digits agree. Those digits cancel, and what is left is mostly the rounding error in cos x, now magnified by one over x squared. At ten to the minus eight, cos x rounds to exactly one. <bookmark mark='d'/> The cure is algebra, not more bits: rewrite one minus cos x as two sine squared of x over two, which subtracts nothing, and the answer stays accurate for small nonzero x.":
        "这个本该温和的函数，展示了抵消。<bookmark mark='a'/>一减 cos x，再除以 x 平方，x 趋近零时趋近二分之一。<bookmark mark='b'/>照这个式子用双精度计算越来越小的 x，直到万分之一还好，之后开始抖动，到十的负八次方就塌成零。<bookmark mark='c'/>原因是 cos x 接近一，相减时相同的前导数字抵消，留下的主要是 cos x 的舍入误差，再被一除以 x 平方放大。x 为十的负八次方时，cos x 恰好舍入成一。<bookmark mark='d'/>办法是代数改写：把一减 cos x 写成二乘 sin 平方的 x 除以二，不再相减，对小的非零 x 就能保持准确。",
    "The second danger is accumulation. <bookmark mark='a'/> Add up a million random numbers in single precision, one at a time. Once the running sum is large, each new small number loses its low bits when it is added, and the losses pile up: the relative error grows with n, and by a million terms it is around ten to the minus five, a hundred times u. <bookmark mark='b'/> Adding in pairs, then pairs of pairs, a tree like chapter four's, keeps the error growing only like log n; numpy does this by default. <bookmark mark='c'/> William Kahan's compensated summation, from 1965, does better with four lines. It keeps a second variable, c, approximating the low bits that the last addition threw away, and feeds them back into the next one. Its error bound does not grow with n at all, to first order, and the curve is flat. Python's math dot fsum tracks partial sums for very high accuracy; some platforms can still double-round the last bit.":
        "第二种危险是积累。<bookmark mark='a'/>用单精度逐个加一百万个随机数。总和变大后，新来的小数相加时会丢低位，损失不断累积：相对误差随 n 增长，到一百万项时约为十的负五次方，是 u 的一百倍。<bookmark mark='b'/>两两相加，再把结果两两相加，像第四章的树，误差增长就只随 log n；numpy 默认采用这种思路。<bookmark mark='c'/>卡汉1965年的补偿求和，用四行代码进一步改进。第二个变量 c 近似记录上一次加法丢失的低位，下一次再补回去。其一阶误差界不随 n 增长，所以曲线平坦。Python 的 math.fsum 追踪部分和，精度很高；某些平台仍可能在最后一位发生双重舍入。",
    "In the Gulf War, a Patriot missile battery":
        "海湾战争中，达兰的一个爱国者导弹连已经连续运行了大约一百小时。<bookmark mark='a'/>它的时钟以整数计数十分之一秒，为了得到以秒为单位的时间，软件把它乘以十分之一，而这个十分之一存放在一个二十四位的定点寄存器里。<bookmark mark='b'/>十分之一没有有限的二进制展开，所以寄存器存的是截断后的值：每个计时单位少了大约十的负七次方秒。<bookmark mark='c'/>一百小时后，三百六十万个计时单位，时钟慢了三分之一秒。一枚飞毛腿导弹在三分之一秒里飞行半公里以上，雷达找错了地方。<bookmark mark='d'/>1991年2月25日，这个导弹连没能拦截一枚飞毛腿，二十八名士兵丧生。修正后的软件已经在路上，第二天就到了。",
    "Five years later, on the first flight of the European Ariane 5":
        "五年后，在欧洲阿丽亚娜5号火箭的首飞中，一个数干脆放不下。<bookmark mark='a'/>惯性导航软件把一个六十四位浮点值，即水平偏差，转换成一个十六位有符号整数，后者的最大值是三万两千七百六十七。<bookmark mark='b'/>这段代码是从阿丽亚娜4号沿用来的，4号较慢的轨迹从未产生这么大的值，所以检查被省掉了。阿丽亚娜5号更快。转换溢出，导航计算机自行关机，而它的备份运行着完全相同的代码，早已以同样的方式失效。发射后三十七秒，火箭偏离航向并解体。修复只需要一次范围检查，正是第2章的教训。",

    # ------------------------------------------------------------------ Wilkinson
    "Chapter twelve. Conditioning and stability.": "第12章。条件与稳定。",
    "When a computed answer is wrong, there are two different suspects. <bookmark mark='a'/> The first is the problem itself. Its condition number measures how much a small relative change in the input can change the exact answer. Subtracting two nearly equal numbers is badly conditioned: a tiny change in either changes the difference enormously. <bookmark mark='b'/> The second is the algorithm. A backward-stable algorithm returns the exact answer to a slightly perturbed question, perturbed by about u. <bookmark mark='c'/> Put together, the error of a stable algorithm is about the condition number times u. For chapter eleven's function, the relative condition number is the absolute value of x cotangent of x over two, minus two. Near zero it is about x squared over six, tending to zero. The problem is well conditioned there; the naive formula is unstable. Rewriting it restores accuracy. But if the problem itself is ill conditioned, no algorithm can recover information already lost in the input. James Wilkinson found that out, painfully, in 1959.":
        "计算答案不对，有两个不同的嫌疑。<bookmark mark='a'/>第一是问题本身。条件数衡量输入很小的相对变化，会让精确答案改变多少。两个相近数相减是病态的：任一个稍变，差值的相对变化都可能很大。<bookmark mark='b'/>第二是算法。向后稳定的算法给出一个略微扰动后的问题的精确答案，扰动量约为 u。<bookmark mark='c'/>合起来，稳定算法的误差约为条件数乘 u。第十一章那个函数的相对条件数，是 x 乘 x 除以二的余切，再减二的绝对值。靠近零时，它约为 x 平方除以六，趋近零。问题在这里条件良好，朴素公式却不稳定，改写能恢复精度。但若问题本身病态，算法无法恢复输入中已经丢失的信息。威尔金森在1959年痛苦地发现了这一点。",
    "Wilkinson was testing a root-finding program":
        "威尔金森当时在伦敦的 Pilot ACE 计算机上测试一个求根程序，挑了一个简单的多项式：根是一、二、三，一直到二十的那个。<bookmark mark='a'/>把它乘开，系数是巨大的整数，从负二百一十一直到二十的阶乘。<bookmark mark='b'/>这是它的根，实轴上的整数。<bookmark mark='c'/>现在改变一个系数，x 的十九次方前面的负二百一十，改变 2 的负二十三次方，大约是它的二十亿分之一，然后观察这些根；这里用六十位数字的精度计算，没有任何舍入干扰。<bookmark mark='d'/>小的根几乎不动。大的根两两相撞，离开实轴：其中十个变成了复数，虚部大到二点八。这不是舍入误差。这是那个略有不同的问题的精确答案。威尔金森后来称之为他作为数值分析学家的职业生涯中最痛苦的经历。",
    "Why are the large roots so fragile?":
        "为什么大的根如此脆弱？<bookmark mark='a'/>把方程 p(r) 等于零对那个系数求导，第 k 个根的敏感度就是 k 的十九次方，除以它到所有其他根的距离之积。<bookmark mark='b'/>对小的根，这不大。对十几中间的根，k 的十九次方是天文数字，而分母却不是：第十六个根的敏感度约为二十亿。<bookmark mark='c'/>二十亿乘以千万分之一的变化，是几百的变化，远远超出线性估计的适用范围，这就是为什么根不只是移动，而是离开了实轴。从系数求根这个问题是病态的，算法上的任何东西都无法弥补。",
    "Wilkinson turned that shock into a discipline. <bookmark mark='a'/> Never compute eigenvalues by forming a characteristic polynomial and finding its roots in ordinary floating point: rounding the coefficients can destroy the information. <bookmark mark='b'/> Choose stable algorithms. Gaussian elimination with pivoting usually works well, but its error bound depends on element growth. QR and the fast Fourier transform have stronger stability guarantees. <bookmark mark='c'/> And report how well conditioned a problem is along with its answer. <bookmark mark='d'/> Every numerical library we use, LAPACK under numpy and MATLAB, and the linear algebra inside every machine learning framework, is built on his theory, and Part 52 of this series returns to it in depth.":
        "威尔金森把震惊变成了学科。<bookmark mark='a'/>不要在普通浮点精度下，先构造特征多项式再求根来计算特征值：系数的舍入可能破坏信息。<bookmark mark='b'/>选择稳定算法。带选主元的高斯消去通常很好，但误差界依赖元素增长。QR 和快速傅里叶变换有更强的稳定性保证。<bookmark mark='c'/>报告答案时，也报告问题的条件好坏。<bookmark mark='d'/>LAPACK、numpy 和 MATLAB 底层的数值库，以及机器学习框架里的线性代数，都建立在这套理论上。第52部分会深入回来讲。",

    # ------------------------------------------------------------------ Formats
    "Chapter thirteen. Beyond IEEE.": "第13章。IEEE 之外。",
    "The same design comes in many sizes.":
        "同样的设计有许多种尺寸。<bookmark mark='a'/>双精度，六十四位，十一位指数和五十二位小数，给出大约十六位十进制有效数字；科学计算生活在这里。单精度给出大约七位。半精度，十六位，给出三位有效数字，最大值只有六万五千。<bookmark mark='b'/>再往下，是过去十年为机器学习发明的格式：bfloat16，以及两种八位格式 FP8，只有勉强一位有效数字。每一行都在指数（为了范围）和小数（为了精度）之间分配它的位，有趣的问题是哪个更重要。",
    "Machine learning answered that question in an unusual way. <bookmark mark='a'/> Google Brain's bfloat16 shares the high-bit layout of a single-precision float: eight exponent bits and seven fraction bits. Conversion normally rounds, rather than just discarding the low bits. IEEE's half precision made the opposite choice, five exponent bits and ten of fraction. <bookmark mark='b'/> For many neural networks, bfloat16 is useful. Gradients span many decades, and its wide exponent range reduces underflow compared with binary16. Many models tolerate low precision, but not every quantity does; accumulation and training recipes still matter. <bookmark mark='c'/> Fewer bits also means more numbers per transfer from memory, which is usually the real bottleneck, and a significand multiplier's area grows roughly with the square of the fraction width. In 2022 the industry agreed on two eight-bit formats, one with more precision for weights and activations and one with more range for gradients. Part 17 of AI, Built trains a model in these formats and measures what they cost.":
        "机器学习给了一个特别的答案。<bookmark mark='a'/>Google Brain 的 bfloat16 与单精度浮点数共享高位布局：八位指数、七位小数。转换通常要舍入，不是简单丢掉低位。IEEE 半精度的取舍相反，五位指数、十位小数。<bookmark mark='b'/>对许多神经网络，bfloat16 很有用。梯度跨很多数量级，较宽的指数范围比 binary16 更能减少下溢。很多模型容忍低精度，但不是所有量都行；累加精度与训练方法仍然重要。<bookmark mark='c'/>位数少，内存每次传输就能装更多数，这往往是瓶颈；尾数乘法器面积大致随小数位宽的平方增长。2022年，业界提出两种八位格式：权重和激活偏重精度，梯度偏重范围。《人工智能，从零构建》第17部分会用它们训练模型并测量代价。",
    "There are other answers altogether. <bookmark mark='a'/> Interval arithmetic stores a lower and an upper bound, and uses IEEE's directed rounding modes to round each end outward, so the true value is guaranteed to lie inside. Its weakness is that it forgets where numbers came from: x minus x, for x between one and two, comes out as minus one to one, not zero. <bookmark mark='b'/> John Gustafson's posits, from 2017, use a variable-length regime to encode scale, spending more bits on precision near one and fewer far away. <bookmark mark='c'/> And when exactness matters more than speed, integers can simply grow, as Python's do: two to the hundred, all thirty-one digits of it. Multiplying such numbers the schoolbook way takes time proportional to the square of their length; a cleverer method, Karatsuba's, waits for Part 19.":
        "也有完全不同的答案。<bookmark mark='a'/>区间算术存储上下界，使用 IEEE 的定向舍入，把两端向外舍入，保证真值在里面。弱点是它忘记了量之间的依赖：x 在一到二之间时，x 减 x 会得到负一到一，而不是零。<bookmark mark='b'/>古斯塔夫森2017年的 posit 用可变长度的 regime 编码尺度，靠近一时留更多精度位，远离时留得更少。<bookmark mark='c'/>当精确比速度更重要，整数可以像 Python 那样不断增长：二的一百次方，有三十一位十进制数。用学校里的方法相乘，时间随长度平方增长；更聪明的 Karatsuba 方法留给第19部分。",

    # ------------------------------------------------------------------ Functions
    "Chapter fourteen. Computing sine, exp and log.": "第14章。计算正弦、指数和对数。",
    "A chip can only add, multiply and divide, so every other function must be built from those. The first step is always to make the argument small. <bookmark mark='a'/> For the exponential, write x as k times log two plus a small remainder r; then e to the x is two to the k times e to the r, and multiplying by two to the k adjusts the exponent for normal, in-range results. Subnormal rounding and overflow need special handling. <bookmark mark='b'/> For the sine, subtract a multiple of pi over two, and the problem becomes a sine or cosine of something less than pi over four. It sounds easy, but for an argument like ten to the twenty-two, the subtraction needs pi to over a hundred bits, or the remainder is pure noise; Mary Payne and Robert Hanek showed how to do it in 1983. <bookmark mark='c'/> For the logarithm, the float's own exponent field already did most of the work.":
        "芯片的基本算术单元做加、乘、除，其他函数要建立在这些运算上。第一步通常是缩小自变量。<bookmark mark='a'/>指数函数把 x 写成 k 乘 log 二，加小余数 r；e 的 x 次方就等于二的 k 次方乘 e 的 r 次方。对规格化且范围内的结果，乘二的 k 次方可以调整指数；非规格化舍入与溢出需要特殊处理。<bookmark mark='b'/>正弦先减去 pi 除以二的整数倍，再求小于 pi 除以四的余数的正弦或余弦。听起来容易，但输入像十的二十二次方这样大时，pi 要有一百多位，余数才不会被噪声淹没；佩恩和哈内克1983年给出了方法。<bookmark mark='c'/>对数函数中，浮点数自己的指数域已经完成了大半工作。",
    "On the small interval, a polynomial does the rest, and the obvious choice, the Taylor series, is the wrong one. <bookmark mark='a'/> Here is the error of e to the x minus its degree-four Taylor polynomial, on the reduced interval. It is perfect at zero and worst at the ends, about four times ten to the minus five. <bookmark mark='b'/> The best polynomial of the same degree, the one that minimizes the largest error, spreads its error evenly. Its error curve touches its maximum six times, alternating in sign: Chebyshev's equioscillation theorem says that is exactly what the best polynomial looks like. <bookmark mark='c'/> With the same five coefficients, the error is seventeen times smaller. Evgeny Remez's exchange algorithm, from 1934, finds it. Libraries often use near-minimax polynomials, with coefficient rounding constraints, tables or rational approximations. Our degree-four polynomial can use Horner's rule: four multiplications and four additions.":
        "在小区间上，多项式完成剩下的工作。直觉会选泰勒级数，但它不是这里的最佳选择。<bookmark mark='a'/>这是缩减区间上 e 的 x 次方减去四次泰勒多项式的误差：零点精确，端点最差，约四乘十的负五次方。<bookmark mark='b'/>同次的最优多项式，也就是让最大误差最小的那个，会把误差摊开。曲线六次触及最大值，正负交替，这正是切比雪夫等振定理刻画的形状。<bookmark mark='c'/>同样五个系数，误差小十七倍。雷梅兹1934年的交换算法能找到它。实际库常用受系数舍入约束的近似极小极大多项式，也会用表格或有理近似。这里的四次式可以用霍纳法则求值：四次乘法、四次加法。",
    "There is also a way to compute sines with no multiplier at all":
        "还有一种完全不用乘法器计算正弦的方法，诞生于一台导航计算机。<bookmark mark='a'/>从一个沿 x 轴的向量开始，把想要的角度放进寄存器 z。<bookmark mark='b'/>第 i 步，把向量旋转正或负的、正切为 2 的负 i 次方的那个角度，选朝向目标的方向，并从 z 中减去这个角度。<bookmark mark='c'/>旋转这样一个角度，只需要乘以 2 的负 i 次方，也就是移位，再加上加法。无论朝哪个方向转，每次旋转都把向量拉长同样的倍数，所以一个常数 K，约为零点六一，在最后把它修正过来。<bookmark mark='d'/>每一步大约增加一位精度。杰克·沃尔德在1959年为 B-58 轰炸机的导航计算机发明了它，叫作 CORDIC。",
    "Here is the run, for an angle of one radian.":
        "这是角度为一弧度时的运行过程。<bookmark mark='a'/>每一行把向量向一边或另一边转一个更小的角度，z 中剩下的角度不断缩小，大致每次减半。<bookmark mark='b'/>十六步之后，向量的坐标给出一的余弦和正弦，准确到大约小数点后五位，只用了移位、加法和一张小小的反正切表。<bookmark mark='c'/>1972年的 HP-35，第一台科学袖珍计算器，就是用这类移位加法算法来计算函数的，而 CORDIC 至今仍在 FPGA、无线电芯片和没有乘法器的小处理器里使用。",

    # ------------------------------------------------------------------ Frontier
    "Chapter fifteen. Frontier: arithmetic's open questions.": "第15章。前沿：算术的未解问题。",
    'f"Chapter six multiplied numbers the way school does':
        "第6章像学校里那样做乘法，所用时间与长度的平方成正比。乘法究竟能有多快？<bookmark mark='a'/>这是 Python 里已有的两个乘法器，在这台"
        "机器上计时。<bookmark mark='b'/>Python 的整数会切换到 Karatsuba 方法，第19部分会推导它，它的时间大约按长度的 {slope_i} 次方增长。"
        "<bookmark mark='c'/>Python 的 decimal 模块对非常长的数用数论变换做乘法：在模算术里做的快速傅里叶变换，所以完全不发生舍入。它的时间"
        "几乎是线性增长的，到一百万位时大约快 {ratio} 倍。",
    "The theory went further than any library. <bookmark mark='a'/> Anatoly Karatsuba broke the square in 1960, Toom and Cook pushed the exponent towards one, and in 1971 Arnold Schönhage and Volker Strassen used the fast Fourier transform to reach n log n times log log n, and conjectured that n log n was the truth. <bookmark mark='b'/> Martin Fürer improved the last factor in 2007, and in 2019 David Harvey and Joris van der Hoeven reached n log n itself, with a Fourier transform in one thousand seven hundred and twenty-nine dimensions. <bookmark mark='c'/> An illustrative asymptotic crossover estimate is two to the seventeen-twenty-nine to the twelfth bits, far beyond practical sizes. That is not a measured or exact threshold. <bookmark mark='d'/> Is n log n optimal? We have a linear unconditional lower bound. A 2019 result gives n log n circuit size for constant-degree Boolean circuits, conditional on a conjecture about network coding. It is not an unconditional runtime bound.":
        "理论走得比现有库更远。<bookmark mark='a'/>卡拉楚巴1960年打破平方时间，Toom 和 Cook 把指数推向一，1971年 Schönhage 和 Strassen 用快速傅里叶变换达到 n log n 乘 log log n，并猜想 n log n 就是答案。<bookmark mark='b'/>Fürer 在2007年改进最后的因子；2019年 Harvey 和 van der Hoeven 用一千七百二十九维傅里叶变换达到 n log n。<bookmark mark='c'/>一个示意性的渐近交叉规模估计，是二的一千七百二十九的十二次方次方位，远超实际规模；这不是实测或精确门槛。<bookmark mark='d'/>n log n 最优吗？目前有无条件的线性下界。2019年的结果在网络编码猜想成立时，为常数度布尔电路给出 n log n 的规模下界；它不是无条件的运行时间下界。",
    'f"The second question is about chapter fourteen\'s functions.':
        "第二个问题关于第十四章的函数。<bookmark mark='a'/>IEEE 标准要求加减乘除和平方根正确舍入，也就是精确答案只舍入一次；对指数、对数和正弦等则是建议。<bookmark mark='b'/>我们在本机用一千万个随机输入测试 NumPy 的单精度指数，参考值是先用 float64 求指数再舍入到 float32。二百个不一致结果用二百位精度复核；这验证了那些样例，不代表所有参考值都已认证。<bookmark mark='c'/>约 {pct}% 的结果与参考值不同，通常差一个末位单位，少数差 {mx} 个。<bookmark mark='d'/>精度和速度都取决于库、CPU 与向量执行路径。这些测量说明，保证最后一位需要的不只是随机测试。",
    "Why is correct rounding hard? <bookmark mark='a'/> Rounding means deciding which of two neighbouring floats the true value is nearer to, which side of halfway it lies. When it lies extremely close to halfway, you have to compute many more digits than the answer itself has before you know. This is the table-maker's dilemma, as old as printed tables of logarithms. <bookmark mark='b'/> How many more? Rigorous error bounds and worst-case searches can answer that. Structured methods can exclude whole ranges rather than evaluate every input. Work by Vincent Lefèvre, Jean-Michel Muller and others found binary64 cases requiring more than twice its fifty-three bits to resolve. <bookmark mark='c'/> CORE-MATH already provides single-precision and many double-precision routines, with proofs for several binary64 functions. As of November 2026, the project reports seven binary64 functions integrated into GNU libc two point forty-three. <bookmark mark='d'/> Complete certified coverage, speed and wider adoption remain active work. This part's research problem explores a bounded search for hard single-precision inputs, and asks what extra evidence would make the search a certificate.":
        "为什么正确舍入这么难？<bookmark mark='a'/>舍入要判断真值更靠近相邻浮点数中的哪一个，也就是在中点哪一侧。极靠近中点时，要算远多于答案位数的数字才能知道。这就是古老的制表者困境。<bookmark mark='b'/>多算多少？严格误差界与最坏情形搜索可以回答。结构化方法能排除整片区间，不必逐个输入计算。勒费夫尔、米勒等人的工作找到过需要超过双精度五十三位的两倍，才能判定中点方向的 binary64 情形。<bookmark mark='c'/>CORE-MATH 已提供单精度和许多双精度例程，并为若干 binary64 函数给出证明。截至2026年11月，项目报告七个 binary64 函数已集成到 GNU libc 二点四三。<bookmark mark='d'/>完整的有证明覆盖、高性能与更广泛采用，仍是活跃工作。本部分研究题探索有界的困难单精度输入搜索，并问：还需要什么证据，才能把搜索变成证书？",
    # ------------------------------------------------------------------ Outro
    "What we built in this part. Integers on a clock, with two's complement letting one adder serve signed and unsigned numbers. The ripple-carry adder, and the associative carry operator that turns addition into a parallel prefix, logarithmic in depth. Multipliers as trees of carry-save adders, and division by SRT, with the table that cost Intel half a billion dollars. Pebble's ALU, built and verified. And floating point: a ruler with roughly constant relative precision in the normal range, correctly rounded operations, and the difference between an unstable formula and an ill-conditioned problem.":
        '这一部分搭了什么？钟面上的整数，二的补码让同一加法器处理有符号和无符号数。行波进位加法器，以及把加法变成对数深度并行前缀的结合性进位运算。由进位保留加法器树构成的乘法器，和 SRT 除法，以及让英特尔付出近五亿美元的表格。搭好并验证的 Pebble ALU。还有浮点数：规格化范围内具有近似恒定相对精度的尺子，正确舍入的基本运算，以及不稳定公式和病态问题之间的区别。',
    "Where this comes back.":
        "这些会在哪里再出现。第6部分把这个算术逻辑单元接进 Pebble，第7部分把乘法器和除法器加入它的流水线。并行前缀在第10部分以扫描的形式回来，这是并行编程的基本工具。溢出和整数类型会在第13部分的编译器和第55部分的安全中回来。大整数和快速乘法在第19部分相遇，并在第30部分驱动公钥密码学。舍入与条件会在优化和第52部分的实数中回来，机器检查的算术在第54部分。",
    "In practice: integer overflow is still a common cause of security holes, when a length wraps around and a buffer is allocated too small, which is why Rust provides checked operations and enables overflow checks in default debug builds, and why sanitizers exist. Money is often represented with integer minor units or decimal types, with explicit rounding rules. Numerical libraries, from LAPACK to the maths library behind every sine, are built on Wilkinson's analysis and minimax polynomials. Machine learning trains in bfloat16 and FP8. And since the FDIV bug, chip makers prove their floating-point units correct by machine.":
        '在实践中，整数溢出仍常造成安全漏洞：长度回绕，分配的缓冲区就太小。所以 Rust 提供显式检查的操作，并在默认调试构建里启用溢出检查，也所以我们需要检测工具。钱常用整数最小货币单位或十进制类型表示，并明确舍入规则。LAPACK 到每个正弦背后的数学库，都建立在威尔金森分析和极小极大多项式等方法上。机器学习使用 bfloat16 和 FP8。FDIV 缺陷之后，芯片厂商也用机器证明验证浮点单元。',
    "Seven problems, with full solutions in the part's notes. Pause on any of them. The sixth is a build problem: it asks you to use this series' arithmetic library yourself. The last, marked with a star, is a research problem: a bounded search for hard single-precision exponential inputs. Separate the fast screen from high-precision candidate checks, and ask what would certify its coverage.":
        '七道题，完整解答在这一部分的笔记里，随时暂停。第六题是动手题，要求亲自使用系列的算术库。最后带星的是研究题：有界搜索困难的单精度指数输入。把快速筛查和高精度候选复核区分开，再问什么证据能认证覆盖范围。',
    "Next time: memory and time.":
        "下一次：存储与时间。这一部分的每个电路，在输入一变时就忘掉了它的答案。把一个门的输出接回它自己的输入，它就能记住。第5部分搭建锁存器和触发器，让它们步调一致的时钟，亚稳态的奇特物理，有限状态机，以及 Pebble 将要运行于其上的寄存器和存储器。",
    "The books and papers this part follows are on screen":
        "这一部分依据的书和论文都在屏幕上，也在笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
