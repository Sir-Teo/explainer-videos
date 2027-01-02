"""Chinese narration for cs28: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第28部分：纠错码"

CHAPTERS = {
    "Hook": "被划伤的消息",
    "Channel": "1. 噪声与重复",
    "Distance": "2. 汉明距离",
    "Hamming": "3. 汉明(7,4) 码",
    "Bounds": "4. 一个码能有多好？",
    "Fields": "5. 有限域",
    "ReedSolomon": "6. Reed–Solomon 码",
    "Qr": "7. 我们的二维码",
    "Crc": "8. 循环码与 CRC",
    "Shannon": "9. Shannon 定理",
    "Viterbi": "10. 卷积码与 Viterbi 算法",
    "Ldpc": "11. LDPC 码与置信传播",
    "Polar": "12. 极化码",
    "Storage": "13. 存储用的码",
    "Frontier": "14. 前沿：容量与局部性",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Somebody finds a scratched disc with a thousand hours of music on it. You only want one song.":
        "有人找到一张划伤的光盘，上面有一千小时的音乐。你只想听一首歌。<bookmark mark='a'/>非得先把整张盘修好吗？<bookmark mark='b'/>也许只要瞟两三个地方，答案就有了。<bookmark mark='c'/>听起来像作弊。可关于受损消息的一些最新想法，正是从这里来的。",
    # ------------------------------------------------------------------ the opening
    "All your photos are on one disk, and disks die. You could keep three copies, and pay for three disks.":
        "你所有的照片都在一块硬盘上，而硬盘会坏。你可以存三份，花三块硬盘的钱。<bookmark mark='a'/>或者试试这样：写下两个数，把它们的和写在第三张卡片上。<bookmark mark='b'/>随便丢哪一张，另外两张都能告诉你上面写了什么。<bookmark mark='c'/>一张备用卡片照看两张。在一栋每天都有硬盘坏掉的楼里，这办法能用到什么程度？",
    # ------------------------------------------------------------------ the opening
    "You have a box of half-broken umbrellas. Take two of them. Move the good parts into one and the bad parts into the other.":
        "你有一箱半坏的雨伞。拿两把，把好零件装到一把上，坏零件换到另一把上。<bookmark mark='a'/>现在一把更好，一把更坏。<bookmark mark='b'/>对整箱伞反复这样做，最后你会得到一些完好的伞，和一堆废铁。<bookmark mark='c'/>零件一个也没多，可你知道该信哪几把了。对有噪声的电话线，这办法管用吗？",
    # ------------------------------------------------------------------ the opening
    "Somebody has spilled tea on your crossword. You can't quite read a letter in the word across.":
        "有人把茶洒在你的填字游戏上。横着的词里有个字母看不清。<bookmark mark='a'/>可是竖着的词告诉你，那是 R。这下横着的词通了，又定下两个字母。<bookmark mark='b'/>每个词都在帮它的邻居，一轮又一轮，直到整张格子都清楚了。<bookmark mark='c'/>一条受损的消息，能不能也这样把自己清理干净？",
    # ------------------------------------------------------------------ the opening
    "You go for a walk, and your phone draws your path. Some of the dots are in the river.":
        "你出去散步，手机画下你的路线。有几个点落在河里。<bookmark mark='a'/>你当然没有游泳。你一直走在小路上，而小路只在某些地方相交。<bookmark mark='b'/>那么哪条路线和这些点最吻合？可能的路线有几百万条。<bookmark mark='c'/>难道要每一条都试？",
    # ------------------------------------------------------------------ the opening
    "Two people are trying to talk at a party. The louder the music, the more they have to repeat.":
        "派对上，两个人想说话。音乐越响，他们重复得越多。<bookmark mark='a'/>要想真有把握，似乎得越说越慢，慢到几乎什么也没说。<bookmark mark='b'/>可是在1948年，有一个人证明并非如此。每一种噪声都有一个限速。只要不超过它，你想要多大的把握都行。<bookmark mark='c'/>这怎么可能？",
    # ------------------------------------------------------------------ the opening
    "You're typing in a long card number, and the page says it's wrong before you've even pressed pay. It hasn't asked your bank.":
        "你正在输入一长串卡号，还没点付款，页面就说错了。它并没有去问银行。<bookmark mark='a'/>最后一位是由其他各位算出来的，而你输入的对不上。<bookmark mark='b'/>它说不出你错在哪一位，只说：再试一次。<bookmark mark='c'/>这样很便宜，而且往往就够了。怎样才能发现几乎每一个错误？",
    # ------------------------------------------------------------------ the opening
    "A band prints its poster with a QR code, and puts its logo right over the middle. Part of the code has simply gone.":
        "一支乐队在海报上印了二维码，还把标志直接盖在正中间。码的一部分就这么没了。<bookmark mark='a'/>你拿手机一照，网页照样打开。谁也没告诉手机那里有个标志。<bookmark mark='b'/>用手遮住一半，它就不灵了。<bookmark mark='c'/>那么能遮掉多少？缺的那部分又是从哪里来的？",
    # ------------------------------------------------------------------ the opening
    "Somebody draws a straight line and reads you five points on it. Four of them lie in a row, and the fifth is somewhere else.":
        "有人画了一条直线，把上面的五个点念给你听。四个点排成一行，第五个却在别处。<bookmark mark='a'/>你一眼就知道错的是哪个，也知道它本来该在哪里。<bookmark mark='b'/>两个点就能定下一条直线，另外三个是保险。<bookmark mark='c'/>那么，如果一条消息就是一条曲线呢？",
    # ------------------------------------------------------------------ the opening
    "On a clock, nine plus five is two. Adding works, and so does taking away.":
        "在钟面上，九加五等于二。加法行得通，减法也行。<bookmark mark='a'/>现在试试除法。几乘以二等于一点钟？你转上一整天，也落不到一上。<bookmark mark='b'/>所以在这只钟上，没法做除法。<bookmark mark='c'/>换成七个小时的钟，就总能做。为什么是七？修复受损数据的人，又为什么在乎这个？",
    # ------------------------------------------------------------------ the opening
    "It's a hot day, and people are putting towels on a beach. Everybody wants some space around them.":
        "天很热，大家在沙滩上铺毛巾。每个人都想在周围留点空地。<bookmark mark='a'/>要的空地越多，能铺的毛巾就越少。<bookmark mark='b'/>你可以量一量沙滩，然后说：再多也不会超过这么多条。<bookmark mark='c'/>可真实的人群总会留下空隙。那么怎么铺最好？对消息来说，人们已经找了七十年。",
    # ------------------------------------------------------------------ the opening
    "Think of a day of the week, and don't tell me. I'll find it with three questions, and you only say yes or no.":
        "心里想一个星期几，别告诉我。我问三个问题就能猜中，你只说是或不是。<bookmark mark='a'/>三个回答有八种可能。七天够用，还剩一种，留给“我没选”。<bookmark mark='b'/>现在假设要找的不是星期几，而是七位里坏掉的那一位。<bookmark mark='c'/>你会问哪三个问题？",
    # ------------------------------------------------------------------ the opening
    "You get a message that says: I saw an elephent. One letter is wrong, and you don't even slow down, because no other word is close.":
        "你收到一条消息：I saw an elephent。错了一个字母，你连停都没停，因为附近没有别的词。<bookmark mark='a'/>再看这一句：I saw a bat。还是 cat？<bookmark mark='b'/>错一个字母，就换了一种动物，而且谁也看不出来。<bookmark mark='c'/>所以，彼此离得远的词能自己保护自己。要离多远才够？",
    # ------------------------------------------------------------------ the opening
    "A friend shouts a phone number across a windy beach, and the wind takes one of the digits. Again, you shout.":
        "风很大的海滩上，朋友朝你喊一个电话号码，有一位数字被风吹走了。你喊：再说一遍。<bookmark mark='a'/>喊了三遍，你相信听到次数最多的那个。<bookmark mark='b'/>这管用，可是要花三倍的时间。<bookmark mark='c'/>要是风再大些，你们得喊到天黑。除了重复，还有更好的办法吗？",
    # ------------------------------------------------------------------ the opening
    "Next time, secrets. So far the noise was blind.":
        "下一部，讲秘密。到目前为止，噪声是盲目的。<bookmark mark='a'/>现在有人存心要骗你。<bookmark mark='b'/>我们会从数字母和恩尼格玛讲起，<bookmark mark='c'/>讲到一种可以证明什么都不泄露的密码。<bookmark mark='d'/>然后在同一个字节的域上，搭起 AES，也就是保护你消息的那个密码。",
    # ------------------------------------------------------------------ the opening
    "If you build things, here's the short version. Check for damage everywhere, and ask again when you find it. Repair it on the spot only where you can't ask again: in memory, from space, in a broadcast. Find out what's missing if you can, because known gaps cost half as much. Keep copies if repairs must be quick, and use a code if space is what costs you. And use a library that's been tested. These sums are easy to get slightly wrong, which is why we checked ours against two of them.":
        "如果你是动手做东西的人，要点是这些。处处检查有没有损坏，发现了就要求重发。只有没法重发的地方才当场修复：内存里、太空来的信号、广播。能弄清缺了什么就弄清，因为已知的空缺代价减半。修复必须快，就多存副本；空间花钱，就用编码。还有，用经过测试的库。这些计算很容易出点小错，所以我们拿自己的和两个库核对过。",
    # ------------------------------------------------------------------ the opening
    "You'll meet these again. The field of bytes sits at the heart of the cipher in Part 29. In Part 30 a curve splits a secret among friends. Parts 34 and 36 put checksums into file systems and networks, and Part 45 works out how long your data really lasts in the cloud. And in Part 53, quantum computers can't do without any of this.":
        "这些你还会再遇到。字节组成的域，是第29部分那个密码的核心。在第30部分，一条曲线把秘密分给几个朋友。第34和第36部分把校验和放进文件系统和网络，第45部分算出你的数据在云里究竟能存多久。到了第53部分，量子计算机一样也离不开它们。",
    # ------------------------------------------------------------------ the opening
    "Here's what we built. We started by shouting everything three times. Hamming distance showed why words should stand far apart, and Hamming's code names the bad bit. The bounds say how good any code can be. The field of bytes gave us curves that heal themselves, and our own QR code survived two scratches out of three. Checksums notice what they can't repair. Shannon's theorem says how fast you can go through noise. And Viterbi's trellis, the crossword and the umbrella trick showed how people finally got there.":
        "我们搭起了这些。一开始，我们把什么都喊三遍。汉明距离说明了词与词为什么该站得远一些，汉明码能点出坏掉的那一位。各种界限说明一个码最好能有多好。字节组成的域给了我们能自己愈合的曲线，我们自己的二维码，三次划伤挺过了两次。校验和能发现自己修不好的错误。香农定理说明穿过噪声最快能有多快。而 Viterbi 的网格、填字游戏和雨伞把戏，展示了人们最后是怎样走到那里的。",
    # ------------------------------------------------------------------ the opening
    "Here's what's still open.":
        "还没有答案的是这些。<bookmark mark='a'/>有没有哪种很长的二进制码能胜过随机挑选？<bookmark mark='b'/>沙滩上的那道缺口里，真相究竟在哪里？<bookmark mark='c'/>我们能不能写出一个哪怕和随机一样好的码？<bookmark mark='d'/>如果可以看三处来恢复一位，码能有多短？<bookmark mark='e'/>对短消息，就像你的手机整天在发的那些，快速解码器能做到多好？<bookmark mark='f'/>在极限附近，有没有快速解码 Reed–Muller 码的方法？<bookmark mark='g'/>这部影片的研究题，取的是第五个问题的一个小例子，你可以动手跑一跑。",
    # ------------------------------------------------------------------ the opening
    "In 2021 two breakthroughs came at once.":
        "2021年，两个突破同时到来。<bookmark mark='a'/>假设你只想知道一张盘有没有损坏，而且只看几个随机的地方。<bookmark mark='b'/>几十年来没人知道，能不能做到这一点又不付出代价，比如更长的长度，或者更差的抗损能力。<bookmark mark='c'/>能。两个团队各自找到了这样的码，用的是处处都连得很紧的网络。<bookmark mark='d'/>其中一个构造，还带来了第一批真正好的量子计算机用的码，这个问题悬了二十年。<bookmark mark='e'/>没有纠错，那些机器根本没法工作。<bookmark mark='f'/>而瞟一眼就能检验的码，正是那些瞟一眼就能检查的证明的材料。",
    # ------------------------------------------------------------------ the opening
    "Here's how to get one song off the scratched disc.":
        "从划伤的光盘上取出一首歌，办法是这样的。<bookmark mark='a'/>把你那些位的每一种可能组合的奇偶性都存下来。想知道第i位，就随机挑一种组合，查两个答案：带上这一位的，和不带的。两者不同，这一位就是1。<bookmark mark='b'/>单看每个答案，都在随机的地方。所以只坏了一小部分时，你几乎总是对的，还可以问十五次再投票。<bookmark mark='c'/>这叫局部可解码的码。<bookmark mark='d'/>不过代价极其巨大：每多一位，长度就翻倍。只看两处，这躲不掉。看三处呢，没人知道能短到什么程度。",
    # ------------------------------------------------------------------ the opening
    "Some of the newest results are about the oldest codes.":
        "一些最新的结果，说的是最老的码。<bookmark mark='a'/>Reed–Muller 码可以追溯到1954年。还是多项式，只是这次有许多变量。<bookmark mark='b'/>它们能达到香农极限吗？对丢失的位，答案在2016年到来：能，靠的是它们的对称性。<bookmark mark='c'/>对翻转的位，Emmanuel Abbe 和 Colin Sandon 在2023年证明了，离这些码的发明将近七十年。<bookmark mark='d'/>还有一个想法。损坏太多、给不出唯一答案时，就交出一份短名单。<bookmark mark='e'/>Madhu Sudan 在1997年证明，这能远远超过通常的界限。<bookmark mark='f'/>Venkatesan Guruswami 和 Atri Rudra 则把它推到了任何方法都无法再超过的地步。",
    # ------------------------------------------------------------------ the opening
    "What if a million people are all listening, and each one misses something different?":
        "要是有一百万人在听，而每个人漏掉的都不一样呢？<bookmark mark='a'/>Michael Luby 在2002年的答案是：发送混合物。每个包都是随机几块的异或。<bookmark mark='b'/>发送方从不停下，像一座喷泉。你把杯子伸过去，接满为止，接到哪几滴都无所谓。<bookmark mark='c'/>要分开它们，就找一个只含一块未知内容的包。这一块现在知道了，把它从其他包里去掉，再找一遍。<bookmark mark='d'/>一百块时，我们大约多要百分之三十；一万块时，只多要百分之九。<bookmark mark='e'/>后来的版本叫 Raptor 码，只多要百分之几。它被用来向手机广播。",
    # ------------------------------------------------------------------ the opening
    "In a big data centre, something breaks every day.":
        "在大型数据中心里，每天都有东西坏。<bookmark mark='a'/>简单的办法是什么都存三份。<bookmark mark='b'/>Reed–Solomon 码便宜得多。把数据切成十块，再加四块校验。任意四块都可以坏，而你只存了一点四倍。Facebook 就这样保存过较旧的照片。<bookmark mark='c'/>可是丢了一块，要读另外十块才能重建。<bookmark mark='d'/>微软给每个小组多加了一点校验。所以最常见的修复，也就是只丢一块时，只要读六块。<bookmark mark='e'/>最少读多少就行？如今这已经是一整个研究领域。",
    # ------------------------------------------------------------------ the opening
    "How do you read it back? <bookmark mark='a'/> One bit at a time, and each decision helps the next. It's about as quick as sorting. <bookmark mark='b'/> When there's plenty of room below the limit, the longer code does better. Near the limit, both fall over. <bookmark mark='c'/> For messages of a practical size, this is a bit too trusting. So Tal and Vardy keep a few candidates alive, and let a small checksum choose between them. <bookmark mark='d'/> In 2016 these codes were picked for the control channels of 5G. From Arıkan's paper to billions of phones took about ten years.":
        "怎么把它读回来？<bookmark mark='a'/>一次一位，每个决定都帮到下一个。速度和排序差不多。<bookmark mark='b'/>离极限还有很大余地时，长的码更好。接近极限时，两个都垮了。<bookmark mark='c'/>对实际大小的消息，这样有点太轻信了。所以 Tal 和 Vardy 同时保留几个候选，再让一个小小的校验和来挑。<bookmark mark='d'/>2016年，这种码被选进了5G的控制信道。从 Arıkan 的论文到几十亿部手机，大约用了十年。",
    # ------------------------------------------------------------------ the opening
    "In 2009 Erdal Arıkan found a way to do the umbrella trick with noisy lines.":
        "2009年，Erdal Arıkan 找到了对有噪声的线路玩“雨伞把戏”的办法。<bookmark mark='a'/>拿一条线路，每一位有一半机会丢失。<bookmark mark='b'/>现在用它两次。第一次发两位的混合，第二次单发第二位。第一位要两次都到才行，所以更吃亏。可一旦知道了它，第二位就有两次机会，所以更占便宜。<bookmark mark='c'/>反复这样做。这是最多到六十四条时得到的全部线路，它们越分越开。<bookmark mark='d'/>到一千零二十四条，三分之一几乎完美，三分之一几乎没用。<bookmark mark='e'/>总量从不改变。所以最后变得完美的比例，恰好就是香农的容量。把数据放在那里，其余的都发零。",
    # ------------------------------------------------------------------ the opening
    "Its history is strange. <bookmark mark='a'/> In the 1960s no computer could run it, and it was forgotten for thirty years. <bookmark mark='b'/> Then in 1993 three people in France, Berrou, Glavieux and Thitimajshima, presented turbo codes. Two simple decoders pass their beliefs to each other, over and over. <bookmark mark='c'/> They said they'd got almost to Shannon's limit, and many people assumed they'd made a mistake. They hadn't. And it turned out to be Gallager's idea in another form. <bookmark mark='d'/> In 1996 David MacKay and Radford Neal found the old codes again, and they were just as good. <bookmark mark='e'/> Today they're in Wi-Fi, in satellite television, in 5G and in the drive inside your laptop. <bookmark mark='f'/> Turbo codes carried 3G and 4G, and they still talk to spacecraft.":
        "它的历史很奇怪。<bookmark mark='a'/>上世纪六十年代没有计算机跑得动它，它被遗忘了三十年。<bookmark mark='b'/>到1993年，法国的三个人，Berrou、Glavieux 和 Thitimajshima，提出了Turbo码。两个简单的解码器一遍又一遍地互相交换看法。<bookmark mark='c'/>他们说自己几乎到了香农极限，许多人以为他们弄错了。并没有错。而且它其实是 Gallager 的想法换了个样子。<bookmark mark='d'/>1996年，David MacKay 和 Radford Neal 重新发现了那些老码，它们同样好。<bookmark mark='e'/>今天它们在 Wi-Fi 里，在卫星电视里，在5G里，也在你笔记本的固态硬盘里。<bookmark mark='f'/>Turbo码承载了3G和4G，至今还在和航天器通话。",
    # ------------------------------------------------------------------ the opening
    "We built one with four thousand eight hundred bits, half of them checks, and sent a hundred noisy blocks at each level.":
        "我们造了一个四千八百位的码，其中一半是校验，在每种噪声下发了一百个块。<bookmark mark='a'/>噪声小时，一百块全都回来了。再大一点，突然几乎一块也回不来。就像一脚踏下瀑布。<bookmark mark='b'/>Richardson 和 Urbanke 算出了这类很长的码的边缘在哪里：大约百分之八点四。真正的极限是十一。<bookmark mark='c'/>对丢失的位，同样的计算一行就写得下，得到大约百分之四十三，而最好也只能到五十。<bookmark mark='d'/>要更接近，就让有些位参加更多的规则。2001年，一个团队设计出的码，离香农极限只差一根头发丝。",
    # ------------------------------------------------------------------ the opening
    "Robert Gallager thought of the crossword in 1960, in his thesis.":
        "Robert Gallager 在1960年的论文里就想到了这种“填字游戏”。<bookmark mark='a'/>一边是位，另一边是规则。每条规则只管六个位，每个位只在三条规则里。<bookmark mark='b'/>各个位先从听到的出发，说出自己有多大把握。<bookmark mark='c'/>每条规则看看它的其他位，然后回答：那么你应该是1。<bookmark mark='d'/>它们来回交谈，直到每条规则都满意。这叫置信传播。因为每条规则都很小，所以哪怕消息很长，一轮也很快。",
    # ------------------------------------------------------------------ the opening
    "We sent twenty thousand random bits at each level of noise.":
        "每种噪声水平，我们都发了两万个随机位。<bookmark mark='a'/>百分之二的位翻转时，一万位里大约剩下六个半错误，而不是两百个。到百分之零点五时，一个也没剩。<bookmark mark='b'/>真实的系统用六十四种状态。它们不只问“是1还是0”，还问接收方有多大把握。<bookmark mark='c'/>这种解码器失手时，错误会扎堆出现。1966年，David Forney 看出了对策：在外面再包一层 Reed–Solomon 码。<bookmark mark='d'/>这对搭档随旅行者号上了天。这类码也跑在早期的手机和早期的 Wi-Fi 里。",
    # ------------------------------------------------------------------ the opening
    "Here's a code for a stream that never ends. Peter Elias invented the idea in 1955.":
        "这是给永不结束的数据流用的码。想法来自 Peter Elias，1955年。<bookmark mark='a'/>每一位进入一个小小的存储器，再出来两个校验位。<bookmark mark='b'/>存储器有四种状态。沿时间画出来，每条消息就是穿过这张地图的一条路。<bookmark mark='c'/>收到的是一串点，其中几个是错的。1967年，Andrew Viterbi 看出了怎样找到最好的路。两条路相遇时，留下较好的那条，另一条永远忘掉。不管后面发生什么，它都追不上来了。<bookmark mark='d'/>所以每一位只要八次比较，不管路有多长。",
    # ------------------------------------------------------------------ the opening
    "Shannon's proof is about room again.":
        "香农的证明讲的又是地方够不够。<bookmark mark='a'/>发送n位，大约有pn位翻转，所以收到的离发出的大致就是这么远。<bookmark mark='b'/>于是每个码字周围有一团“可能收到的字”的云。云有多大，由熵决定。<bookmark mark='c'/>现在随机挑选码字，收到东西时，看它在谁的云里。<bookmark mark='d'/>危险在于它同时落在两团云里。如果码字够少，n越大，这个机会就越小。<bookmark mark='e'/>“够少”的意思是：低于容量。平均来看，随机码管用，所以至少有一个管用。<bookmark mark='f'/>高于容量，就根本放不下。<bookmark mark='g'/>这是个奇怪的证明。它告诉你好码到处都是，却从不拿出一个给你看。",
    # ------------------------------------------------------------------ the opening
    "You can watch the theorem begin to work.":
        "你可以看着这条定理开始起作用。<bookmark mark='a'/>我们完全随机地造码，并用最好的方式解码。<bookmark mark='b'/>翻转百分之五时，还有余地。码越长，失败越少，从百分之十一的块降到百分之五。<bookmark mark='c'/>翻转百分之十五时，噪声太大，码越长反而越糟。<bookmark mark='d'/>正好在界限上，几乎没什么变化。<bookmark mark='e'/>可是有个难处，花了五十年才解决。解码一个随机的码，需要一张极其巨大的表。香农证明了好码存在。他没说怎么用。",
    # ------------------------------------------------------------------ the opening
    "Claude Shannon settled it in 1948, before Hamming had even published.":
        "克劳德·香农在1948年就解决了，那时汉明还没有发表。<bookmark mark='a'/>每个有噪声的信道都有一个数，叫容量。只要发得比它慢，就有错误想多少就多少的码，只是码必须很长。<bookmark mark='b'/>发得比它快，什么码都救不了你。<bookmark mark='c'/>所以噪声只拿走固定的一份，不会更多。如果每十位翻转一位，你仍能用上信道的百分之五十三，几乎没有错误。<bookmark mark='d'/>失去的，恰好是噪声里的不确定性，也就是它的熵。<bookmark mark='e'/>重复的办法把我们压到了百分之四，而且还是没有十足把握。",
    # ------------------------------------------------------------------ the opening
    "What does this catch? <bookmark mark='a'/> The damage is a pattern of flips, and that's a polynomial too. It gets through only if it divides exactly. <bookmark mark='b'/> A short burst never does. Our eight-bit check caught every burst of up to eight bits, and we tried thirty thousand of each length. <bookmark mark='c'/> Bursts of nine get past about once in a hundred and twenty-eight, and random rubbish once in two hundred and fifty-six. <bookmark mark='d'/> With thirty-two bits, every burst up to that length is caught, and random damage gets through once in four billion. <bookmark mark='e'/> But it's no protection against a person. Anybody can change your message and then fix the check.":
        "它能抓住什么？<bookmark mark='a'/>损坏是一种翻转的花样，这也是一个多项式。只有恰好能除尽，它才会漏过去。<bookmark mark='b'/>短的突发错误从不会。我们的八位校验抓住了长度不超过八的每一次突发，每种长度试了三万次。<bookmark mark='c'/>长度为九的，大约一百二十八次漏过一次；随机的乱码，二百五十六次漏一次。<bookmark mark='d'/>用三十二位，不超过这个长度的突发全能抓住，随机损坏四十亿次才漏一次。<bookmark mark='e'/>但它防不住人。谁都可以改掉你的消息，再把校验补上。",
    # ------------------------------------------------------------------ the opening
    "A network can usually just ask again, so it only has to notice. Here's the card trick for data.":
        "网络通常可以要求重发，所以只要能发现就行。这就是卡号那一招，用在数据上。<bookmark mark='a'/>把这些位读成一个由1和0组成的多项式。<bookmark mark='b'/>在末尾添几个零，再除以一个固定的多项式。这里的长除法用的是异或，不用借位。<bookmark mark='c'/>把余数接在消息后面发出去。现在整个就能除尽了。<bookmark mark='d'/>接收方再除一次。有余数，就说明有东西变了。<bookmark mark='e'/>在硬件里，这只是排成一行的几个单元，每个时钟吃进一位。<bookmark mark='f'/>三十二位的版本守护着每个以太网帧、每个zip文件和每张PNG图片。我们的结果和标准的一样。",
    # ------------------------------------------------------------------ the opening
    "Now we damage it, three ways.":
        "现在用三种方式弄坏它。<bookmark mark='a'/>一道小划痕毁掉八个字节。解码器自己最多能找出十一个，所以文字回来了。<bookmark mark='b'/>更长的一块污渍毁掉十五个。太多了，解码器宁可放弃，也不乱猜。可是扫描器看得见油漆在哪里。告诉解码器它碰到了哪十八个字节，这没有超出它能填补的二十二个。文字又回来了。<bookmark mark='c'/>现在是整整一条，碰到二十四个字节。什么办法都没用，解码器也如实说了。",
    # ------------------------------------------------------------------ the opening
    "Here's where each byte lives.":
        "每个字节住在这里。<bookmark mark='a'/>每一个占八个小方格，两格宽的一块，从右下角开始蜿蜒上下。<bookmark mark='b'/>前二十二个是消息：类型、长度和文字，再加一点填充。<bookmark mark='c'/>后二十二个是校验。用消息除以某个多项式，留下余数。<bookmark mark='d'/>所以，把整个码看作一个多项式，它在二十二个特殊的地方等于零。解码器先看那里。全是零，就没有问题。不是零，就是哪里受损的线索。",
    # ------------------------------------------------------------------ the opening
    "Masahiro Hara's team at Denso Wave designed the QR code in 1994, to keep track of car parts. Here's how to read one.":
        "1994年，Denso Wave 公司原昌宏的团队设计了二维码，用来追踪汽车零件。读法是这样的。<bookmark mark='a'/>三个大方块告诉相机它在哪里、哪边朝上。<bookmark mark='b'/>点线和小方块让网格在弯曲的表面上也保持端正。<bookmark mark='c'/>十五个位说明其余部分是怎么写的，存了两遍。<bookmark mark='d'/>剩下的都是数据，四十四个字节排成之字形。上面再盖一层图案，免得出现大片空白。<bookmark mark='e'/>其中一半是校验字节。这足以修好任意十一个错误字节，或者二十二个已知位置的缺失字节。<bookmark mark='f'/>我们的码和标准库一格不差，所以你的手机能读。",
    # ------------------------------------------------------------------ the opening
    "You've used these codes all your life.":
        "这些码你用了一辈子。<bookmark mark='a'/>它们在光盘上，一道划痕能抹掉几千位。它们随旅行者号的照片一起回家。它们在二维码里，在数字电视里，也在大型磁盘阵列里。<bookmark mark='b'/>它们按字节工作，所以一道长划痕只毁掉几个符号。<bookmark mark='c'/>而且当你知道丢的是什么，比如一块坏掉的硬盘，每个空缺只花一个校验符号，而不是两个。",
    # ------------------------------------------------------------------ the opening
    "Let's look at that second case.":
        "来看第二种情况。<bookmark mark='a'/>九个值没了六个，而你知道是哪些。<bookmark mark='b'/>经过剩下三个点的这种曲线只有一条，而且有公式。<bookmark mark='c'/>每个幸存的点有一条自己的小曲线，在自己那里等于一，在另外两个点等于零。按正确的高度放大，再加起来。<bookmark mark='d'/>得到五、三、二，丢掉的每个值也跟着回来了。<bookmark mark='e'/>所以，修补已知的空缺，代价只有修复隐藏错误的一半。",
    # ------------------------------------------------------------------ the opening
    "Now damage it. <bookmark mark='a'/> Three of the nine heights are wrong, and nobody says which. <bookmark mark='b'/> Elwyn Berlekamp and Lloyd Welch had a lovely idea. Invent a second curve, E, that's zero exactly at the bad places. Multiply everything by it, and the bad points can't do any harm. What's left is a set of ordinary linear equations. <bookmark mark='c'/> Solve them, and out come the message, five, three, two, and the three bad places too. The red points jump back onto the curve. <bookmark mark='d'/> With nine values you can repair three errors. <bookmark mark='e'/> If you know which values are missing, you can lose six, because three points fix the curve. <bookmark mark='f'/> Real decoders do the same job with faster methods, and ours does too.":
        "现在把它弄坏。<bookmark mark='a'/>九个高度里有三个是错的，没人说是哪三个。<bookmark mark='b'/>Elwyn Berlekamp 和 Lloyd Welch 想到一个妙招。造出第二条曲线E，它恰好在坏的地方等于零。把一切都乘上它，坏点就再也捣不了乱。剩下的是一组普通的线性方程。<bookmark mark='c'/>解出来，就得到消息：五、三、二，还有那三个坏的位置。红点跳回了曲线上。<bookmark mark='d'/>九个值能修好三个错误。<bookmark mark='e'/>如果知道缺的是哪些值，丢六个也行，因为三个点就能定下曲线。<bookmark mark='f'/>真正的解码器用更快的方法做同样的事，我们的也是。",
    # ------------------------------------------------------------------ the opening
    "In 1960 Irving Reed and Gustave Solomon turned this into a code.":
        "1960年，Irving Reed 和 Gustave Solomon 把它变成了一种码。<bookmark mark='a'/>消息是三个数。它们决定一条曲线的形状。<bookmark mark='b'/>发出去的，是这条曲线在九个地方的高度。<bookmark mark='c'/>所以三个数进去，九个数出来。<bookmark mark='d'/>两条这样的不同曲线最多相交两次。所以两条不同的消息，九处里至少有七处不一样。<bookmark mark='e'/>用九个数传三个数，没有哪种码能做得更好。<bookmark mark='f'/>其实这些计算是在一只有一千零九个小时的钟上做的。这里的数都没那么大，所以你可以想象成普通的抛物线。",
    # ------------------------------------------------------------------ the opening
    "Why that polynomial? <bookmark mark='a'/> There are two hundred and fifty-six to choose from, and thirty of them can't be factored. Any of those gives you the same field, with the names shuffled. <bookmark mark='b'/> For sixteen of them, doubling also runs through every byte. QR codes use one of those. <bookmark mark='c'/> AES, the cipher in the next film, chose one where it doesn't. There you multiply by three instead. <bookmark mark='d'/> We checked every one by brute force, and the old counting formulas agree.":
        "为什么是那个多项式？<bookmark mark='a'/>可选的有二百五十六个，其中三十个不能分解。这三十个给出的都是同一个域，只是名字打乱了。<bookmark mark='b'/>其中十六个，不断加倍还能走遍每个字节。二维码用的就是其中一个。<bookmark mark='c'/>AES，也就是下一部影片里的密码，选的那个不行。在那里要改成乘以3。<bookmark mark='d'/>每一个我们都用蛮力查过，古老的计数公式也得出同样的数。",
    # ------------------------------------------------------------------ the opening
    "Computers like bytes, and there are two hundred and fifty-six of those. That's a power of two, so a field of bytes exists.":
        "计算机喜欢字节，字节一共二百五十六种。这是2的幂，所以存在一个由字节组成的域。<bookmark mark='a'/>把八个位读成一个多项式的系数。<bookmark mark='b'/>两个字节相加，就做异或。相乘，就把多项式乘起来，再除以一个固定的、不能分解的多项式，留下余数。<bookmark mark='c'/>从1开始不断加倍：2、4，一直到128。再下一个就太大了，余数是29。<bookmark mark='d'/>继续下去，除了零，每个字节都遇到，而且只遇到一次。<bookmark mark='e'/>所以在这个域里，每个字节都是2的某个幂，要相乘，把指数加起来就行。计算尺就是这样工作的。<bookmark mark='f'/>而加倍只是移位，有时再做一次异或。硬件最喜欢这个。",
    # ------------------------------------------------------------------ the opening
    "We need numbers we can calculate with, and only a limited supply of them.":
        "我们需要能拿来计算的数，而且数量有限。<bookmark mark='a'/>域是这样一个集合：可以加、减、乘，还能除以零以外的任何数。<bookmark mark='b'/>小时数是素数的钟就是一个。在这张七的乘法表里，每一行都有一个1，所以每个数都有一个可以用来做除法的搭档。<bookmark mark='c'/>八个小时就不行。二乘四等于零，二没有搭档。<bookmark mark='d'/>替你修复数据的正是这个事实：在域里，d次多项式最多只在d个地方等于零。<bookmark mark='e'/>Évariste Galois 发现，素数的每个幂都对应一个域，此外再没有别的。",
    # ------------------------------------------------------------------ the opening
    "Very rarely, the towels fit with no gaps at all.":
        "极偶尔，毛巾能铺得一点空隙都没有。<bookmark mark='a'/>1949年，Marcel Golay 找到一种码，用二十三位传十二位。<bookmark mark='b'/>我们把全部四千零九十六个码字列了出来。任何两个至少有七处不同，所以它能修好任意三个错误。<bookmark mark='c'/>数一数离一个码字不超过三次翻转的字：两千零四十八个。这些球合起来正好填满整个空间，不重不漏。<bookmark mark='d'/>1973年有人证明，除了重复码和汉明码，完美的二进制码再没有别的尺寸。<bookmark mark='e'/>稍长一点的版本，传回了旅行者号拍的木星和土星彩色照片。<bookmark mark='f'/>它还引出了二十四维空间里堆球的最好方法，这在2017年得到了证明。",
    # ------------------------------------------------------------------ the opening
    "Here's the beach for codes.":
        "这就是编码的沙滩。<bookmark mark='a'/>越往右，码字彼此站得越远。越往上，信道浪费得越少。<bookmark mark='b'/>有些事做不到，这几条曲线就是界限。一条是毛巾的道理：码字周围的球得放得下。更巧妙的一条来自 McEliece、Rodemich、Rumsey 和 Welch。<bookmark mark='c'/>从下面看，Gilbert 和 Varshamov 证明了什么一定做得到。随机挑码字就行。<bookmark mark='d'/>两者之间有一道缺口，近七十年没人合上它。蓝点是短码，而这些曲线只管很长的码。<bookmark mark='e'/>甚至没人知道有哪一族很长的二进制码，能胜过随机挑选。",
    # ------------------------------------------------------------------ the opening
    "How much does it help? <bookmark mark='a'/> With no code, the errors are just the errors. Repeating three times helps a lot, and costs two thirds of the channel. Hamming does almost as well and wastes much less. If one bit in a hundred flips, it leaves under nine wrong in ten thousand, instead of a hundred. <bookmark mark='b'/> Our simulations agree with the sums. <bookmark mark='c'/> This code is still at work in servers. Their memory stores eight check bits with every sixty-four. <bookmark mark='d'/> It repairs any single flip and notices any two. That protects you from cosmic rays. Attackers have learned to flip several bits at once, though, and that can get through.":
        "这能帮上多少？<bookmark mark='a'/>没有编码，错误就原样留着。重复三遍帮助很大，却要花掉三分之二的信道。汉明码几乎一样好，浪费却少得多。如果每一百位翻转一位，它让一万位里的错误从一百个降到不足九个。<bookmark mark='b'/>我们的模拟和计算吻合。<bookmark mark='c'/>这种码今天还在服务器里工作。它们的内存每六十四位就存八个校验位。<bookmark mark='d'/>任何一位翻转都能修好，任何两位都能发现。这能替你挡住宇宙射线。不过攻击者学会了同时翻转好几位，那就可能漏过去。",
    # ------------------------------------------------------------------ the opening
    "Here are your three questions, written as a table.":
        "你的三个问题，写成一张表就是这样。<bookmark mark='a'/>在七个位置的每一个下面，写上它的二进制编号。<bookmark mark='b'/>每一行就是一个圆圈，对完好的字，每一行都是偶数。<bookmark mark='c'/>现在翻转一位。变成奇数的那几行拼出一个二进制数，这个数就是位置。我们的是一零一，也就是五。<bookmark mark='d'/>想做多大都行。有r个校验，就能守住2的r次方减1个位置。<bookmark mark='e'/>而且一点都不浪费。十六个码字，每个周围连自己一共八个字，合起来正好把一百二十八个字填满，不重不漏。这样的码叫做完美码。",
    # ------------------------------------------------------------------ the opening
    "The smallest distance between two codewords decides everything. Call it d.":
        "两个码字之间的最小距离决定一切。把它叫做d。<bookmark mark='a'/>翻转少于d位，不可能把一个码字变成另一个，所以你总能发现。要是翻转的不到d的一半，最近的码字仍然是对的那个。<bookmark mark='b'/>你也可以两样搭配：修好几处，同时还能发现更多。<bookmark mark='c'/>如果知道缺的是哪些位置，就更容易。最多d减一个空缺都能填上，因为只有一个码字和剩下的相符。撕破的二维码就是这样读出来的。",
    # ------------------------------------------------------------------ the opening
    "So, say everything several times.":
        "那就把每样东西都说几遍。<bookmark mark='a'/>每一位发n次，让对方投票。只有超过一半的副本翻转，才会出错。<bookmark mark='b'/>如果每十位翻转一位，三份副本剩下不到百分之三的错误，九份不到千分之一。可每n位里只有一位是真正的新消息。<bookmark mark='c'/>二十五份时，大约六百万位才错一位，而信道只有百分之四在干活。<bookmark mark='d'/>上世纪四十年代的工程师把这当成定律：想越有把握，就得越慢，没有尽头。这是错的，你会看到。不过先看一张图。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ Hook
    "In 1947 Richard Hamming was running calculations on a relay computer at Bell Labs.":
        "1947年，Richard Hamming 在贝尔实验室的一台继电器计算机上跑计算。工作日里，出错的作业有操作员重启；到了周末，没有人在。<bookmark "
        "mark='a'/>这台机器用五中取二码存储每一位数字，所以能检测出坏掉的一位。检查一旦报警，它就丢下这个作业去做下一个，到了星期一，Hamming "
        "发现自己的工作没了。<bookmark mark='b'/>他后来这样讲这个故事：既然机器能检测出错误，为什么不能找到错误的位置并把它纠正？<bookmark "
        "mark='c'/>他在1950年发表的答案，开创了纠错码的理论。早两年，Claude Shannon 已经证明了这种码最远能走多远。填平两者之间的差距用了五十年，"
        "这一部分就沿着这条路走。",
    "Here is a code you use every day.":
        "这是一种你每天都在用的码。<bookmark mark='a'/>这个二维码有二十五乘二十五个方块，装着四十四个字节：二十二个是消息，二十二个是校验。你可以"
        "扫一扫。<bookmark mark='b'/>现在把它中间涂掉一块。四十四个字节里有八个错了，而且解码器并不知道是哪八个。<bookmark mark='c'/>它照样读出来："
        "CS, Built, Part 28。<bookmark mark='d'/>到这一部分结束时，我们会亲手搭好每一步：有限域、Reed-Solomon 码，以及找回这条消息的解码器。",
    "Part 28 of Computer Science, Built: Error-Correcting Codes.":
        "计算机科学，从零搭建，第28部分：纠错码。<bookmark mark='a'/>这一部分包括：有噪信道和最简单的码；汉明距离和汉明码；任何码能好到什么程度的"
        "极限，以及一个完美码；有限域、Reed-Solomon 码和我们自己的二维码；用第5部分的移位寄存器搭成的循环冗余校验；Shannon 定理，以及终于达到它的"
        "那些码；存储用的码；还有前沿。",
    # ------------------------------------------------------------------ Channel
    "Chapter one. Noise and repetition.": "第1章。噪声与重复。",
    "Shannon's simplest model of noise is the binary symmetric channel.":
        "Shannon 最简单的噪声模型是二元对称信道。<bookmark mark='a'/>每一位以一减 p 的概率原样通过，以 p 的概率翻转，与其他每一位都相互独立。"
        "<bookmark mark='b'/>它很粗糙，但被宇宙射线击中的存储单元、划花的光盘和微弱的无线电，大体上都像这样。<bookmark mark='c'/>还有别的信道：在"
        "擦除信道里，一位丢了，但你知道是哪一位；真实的噪声也常常成串出现。<bookmark mark='d'/>对付它们，工具都一样：加入冗余，让接收方能把损伤"
        "撤销。",
    "Here is what noise does to a picture, and what codes do about it.":
        "这是噪声对一幅图做的事，以及码能怎样应对。<bookmark mark='a'/>一幅三千八百四十个像素的黑白图像。<bookmark mark='b'/>原样通过一个每二十位"
        "翻转一位的信道，它满是斑点地到达：一百七十九个像素错了。<bookmark mark='c'/>每个像素发三遍再表决，错误降到二十二个，但流量变成三倍。"
        "<bookmark mark='d'/>汉明码，也就是第3章的码，错六十个，而发送的位数还不到两倍。哪种交换更划算取决于信道；这一部分的其余内容，就是要比两者"
        "都做得更好。",
    "The obvious code: say everything several times.":
        "最显然的码：每句话说好几遍。<bookmark mark='a'/>每一位发送 n 次，让接收方做多数表决。只有超过一半的副本翻转，它才会出错。<bookmark "
        "mark='b'/>在每十位翻转一位的信道上，三份副本把错误降到百分之三以下，九份降到千分之一以下。但码率，也就是信道中承载真实数据的比例，按 n "
        "分之一下降。<bookmark mark='c'/>二十五份副本把错误降到大约六百万分之一，这时只有百分之四的信道在承载数据。<bookmark mark='d'/>1940年代的"
        "工程师以为这是一条定律：可靠性越高，代价就是码率越低，没有尽头。Shannon 证明了它是错的，第9章会讲。不过先来看一幅图。",
    # ------------------------------------------------------------------ Distance
    "Chapter two. Hamming distance.": "第2章。汉明距离。",
    "Hamming's first idea was a way to measure how different two words are.":
        "Hamming 的第一个想法，是一种衡量两个字有多不同的办法。<bookmark mark='a'/>汉明距离数出它们不同的位置：这两个字在两处不同。<bookmark "
        "mark='b'/>它像一个真正的距离：从 x 到 z 的代价，绝不会超过经过 y 的代价。<bookmark mark='c'/>在二元对称信道上，每多一次翻转，收到的字"
        "就更不可能出现，所以最可能被发送的码字，就是离收到的字最近的那个。<bookmark mark='d'/>解码变成了几何：找最近的码字。",
    "Picture all words of three bits as the corners of a cube.":
        "把所有三位的字想象成一个立方体的顶点。<bookmark mark='a'/>每一位是一个坐标轴，每条棱是一次翻转。重复码只用两个顶点，零零零和一一一，相隔"
        "三条棱。<bookmark mark='b'/>在每个码字周围画一个球：一次翻转能到达的字。两个球互不接触，所以任何一次翻转，都能退回到较近的码字来纠正。"
        "<bookmark mark='c'/>在四维里，取含偶数个一的八个字，也就是超立方体每隔一个的顶点。任意两个至少相距二。<bookmark mark='d'/>一次翻转落到一个"
        "奇数的字上，所以能被检测出来；但那个字离好几个码字一样近：这个错误无法纠正。",
    "The smallest distance between two codewords decides what a code can do.":
        "两个码字之间的最小距离，决定了一个码能做什么。<bookmark mark='a'/>距离为 d 时，至多 d 减一次翻转永远不能把一个码字变成另一个，所以总能被"
        "检测出来。而至多 d 减一的一半次翻转能被纠正，因为这个半径的球互不重叠。<bookmark mark='b'/>也可以折中：纠正少数错误，同时检测更多。"
        "<bookmark mark='c'/>擦除比错误便宜。如果你知道哪些位置缺了，其中任意 d 减一个都能补上，因为只有一个码字与剩下的部分吻合。第7章的二维码正要"
        "用到这一点。",
    # ------------------------------------------------------------------ Hamming
    "Chapter three. Hamming's code.": "第3章。汉明码。",
    "Hamming's construction fits in a picture.":
        "Hamming 的构造可以装进一幅图。<bookmark mark='a'/>画三个互相重叠的圆。把四个数据位，这里是一零一一，放在四块重叠区域里，再在每个圆独占的"
        "区域放一个校验位，使每个圆里一的个数都是偶数。<bookmark mark='b'/>为四位数据发送七位。<bookmark mark='c'/>现在信道翻转了其中一位。<bookmark "
        "mark='d'/>接收方重新数一遍：圆 A 和 C 是奇数，B 仍是偶数。翻转的那一位一定在 A 和 C 里面、B 外面，而只有一块区域是这样：它是 d 二。"
        "<bookmark mark='e'/>七个位置中的每一个都落在一种不同的圆的组合里，所以任何一次翻转都能被定位并纠正；没有翻转时，每个圆都是偶数。",
    "The same code as a matrix.":
        "同一个码，写成矩阵。<bookmark mark='a'/>把一到七的二进制写成一个三行矩阵 H 的各列。<bookmark mark='b'/>码字就是被 H 映到零的字；H 的每一行"
        "就是三个圆中的一个。<bookmark mark='c'/>如果信道翻转了第 j 位，乘以 H 就得到第 j 列：伴随式用二进制拼出了错误的位置。我们翻转过的字给出一零"
        "一：五。<bookmark mark='d'/>这个构造对任意个校验 r 都成立：二的 r 次方减一个位置，其中除 r 个之外全是数据。<bookmark mark='e'/>而且这个码"
        "是完美的：十六个码字周围半径为一的球各含八个字，合起来恰好把长度为七的全部一百二十八个字各覆盖一次。没有浪费任何空间。",
    "Hamming's construction gives a whole family.":
        "Hamming 的构造给出一整个家族。<bookmark mark='a'/>用 r 个校验时，块长是二的 r 次方减一，码率逐渐逼近一：r 等于七时，七个校验带一百二十位"
        "数据。但每一块不论多长，都仍然只能纠正一个错误。<bookmark mark='b'/>所以长的汉明码适合错误罕见又孤立的信道，比如内存。<bookmark "
        "mark='c'/>最后一行就是你服务器里的那种：六十四个数据位、七个汉明校验位和一个总奇偶位，每个内存字七十二位。",
    "How much does it help?":
        "它帮了多大忙？<bookmark mark='a'/>用对数刻度看：不编码时，错误率就是 p。三倍重复大致把它平方，代价是三分之一的码率。汉明码以七分之四的码率"
        "做得差不多一样好。在每一百位翻转一位时，汉明码留下的错误不到万分之九，而不是一百。<bookmark mark='b'/>模拟的点与精确曲线吻合。<bookmark "
        "mark='c'/>汉明码至今无处不在。纠错内存给每个64位的字配八个校验位：一个汉明码加一个总奇偶位。<bookmark mark='d'/>它能纠正任何一次翻转，"
        "检测任何两次：这是抵御宇宙射线、以及第5部分的 Rowhammer 攻击的一部分防线，不过攻击者后来找到了一次翻转好几位的办法。",
    # ------------------------------------------------------------------ Bounds
    "Chapter four. How good can a code be?": "第4章。一个码能有多好？",
    "Every code trades rate for distance.":
        "每个码都在用码率换距离。<bookmark mark='a'/>对长码，把码率对相对距离作图，也就是最小距离除以码长。图中曲线约束二元码族的极限码率；可纠正错误比例从下方趋近相对距离的一半。<bookmark mark='b'/>有限长度的 Singleton 界是 k 加 d 至多为 n 加一；渐近形式才是码率加相对距离至多为一。汉明界要求互不相交的球装得下。McEliece、Rodemich、Rumsey 和 Welch 的第一线性规划界在较大距离时改进汉明界。极限码率不超过这些上界的最小值。<bookmark mark='c'/>从下面看，Gilbert 和 Varshamov 证明随机码能达到一减相对距离的二元熵。<bookmark mark='d'/>上下界之间的差距已悬而未决近七十年。蓝点是短码，可以高于渐近曲线，两者并不矛盾。<bookmark mark='e'/>是否存在渐近优于随机码的长二元码族，仍然未知。",
    "A few codes meet Hamming's bound exactly.":
        "少数码精确达到有限长度的汉明界。<bookmark mark='a'/>1949年，Marcel Golay 发表了用这个多项式生成的二十三位码，携带十二位数据。<bookmark mark='b'/>我们列出全部四千零九十六码字。最轻的非零码字重量为七，所以能纠正任意三个错误。<bookmark mark='c'/>半径三的球有两千零四十八个字，四千零九十六个这样的球恰好铺满整个二十三维二元空间，因此它是完美码。<bookmark mark='d'/>Tietäväinen 在1973年的结果把非平凡二元完美码的参数限制为重复码、汉明码与 Golay 码的参数。这并未分类所有具有这些参数的非线性码。<bookmark mark='e'/>它的扩展码传回了旅行者探测器拍摄的木星和土星彩色图像。<bookmark mark='f'/>扩展码还用于构造 Leech 格。Cohn 等人在2017年沿用 Viazovska 的方法证明，它实现了二十四维最密球堆积。",
    # ------------------------------------------------------------------ Fields
    "Chapter five. Finite fields.": "第5章。有限域。",
    "The codes of the next chapters compute with polynomials,":
        "接下来几章的码都用多项式计算，所以需要一种数：行为像有理数，但数量有限。<bookmark mark='a'/>这就是域：可以加、减、乘，并且可以除以除零之外"
        "的任何数。<bookmark mark='b'/>模一个素数的整数构成一个域。在这张模七的乘法表里，每一行恰好有一个1，所以每个非零数都有逆。<bookmark "
        "mark='c'/>模八就不行：二乘四等于零，二没有逆。<bookmark mark='d'/>在任何域里，d 次的非零多项式至多有 d 个根。Reed-Solomon 码就靠这一个"
        "事实撑起来。<bookmark mark='e'/>Évariste Galois 发现，每个素数的幂都有一个有限域，其他大小都没有。",
    "Computers want a field whose elements are bytes.":
        "计算机想要一个元素是字节的域。两百五十六是二的八次方，所以这样的域存在。<bookmark mark='a'/>把一个字节读作一个多项式，它的各位就是系数。"
        "<bookmark mark='b'/>加法是异或。乘法：把多项式相乘，再对一个固定的、不能分解的八次多项式取余；二维码用的就是这一个。<bookmark mark='c'/>"
        "现在取 alpha，也就是字节二，它代表 x，不断乘它：一、二、四，一直到一百二十八，然后取余开始起作用，得到二十九。<bookmark mark='d'/>在序列"
        "重复之前，全部两百五十五个非零字节恰好各出现一次。alpha 生成了整个域。<bookmark mark='e'/>所以每个非零字节都是 alpha 的某次幂，乘法变成"
        "指数相加：两次查表加一次加法，就像计算尺用对数做乘法。<bookmark mark='f'/>而乘以 alpha 本身，是一次移位加一次有条件的异或：恰好就是第5部分"
        "的线性反馈移位寄存器。",
    "Why that polynomial?":
        "为什么是那个多项式？<bookmark mark='a'/>系数是比特的八次多项式共有两百五十六个。其中三十个不能分解，这三十个中任何一个都能搭出一个两百五十六"
        "个元素的域；事实上它们搭出的都是同一个域，只是标号不同。<bookmark mark='b'/>其中十六个还是本原的：x 的各次幂走遍每个非零字节。二维码用的是"
        "其中一个。<bookmark mark='c'/>第29部分的 AES 用的是一个不可约但不是本原的多项式，所以它的表是用 x 加一的各次幂造的。<bookmark mark='d'/>"
        "我们用暴力全部检查了一遍；Gauss 的计数公式预言了三十，Euler 函数预言了十六。",
    # ------------------------------------------------------------------ ReedSolomon
    "Chapter six. Reed-Solomon codes.": "第6章。Reed-Solomon 码。",
    "In 1960 Irving Reed and Gustave Solomon turned the root-counting fact into a code.":
        "1960年，Irving Reed 和 Gustave Solomon 把数根的事实变成了一种码。<bookmark mark='a'/>把消息，这里是三个数，读作一个多项式的系数。"
        "<bookmark mark='b'/>码字就是它在九个点上的值。<bookmark mark='c'/>进去三个数，出来九个。<bookmark mark='d'/>两个不同的二次多项式至多在两个"
        "点上相等，因为它们的差至多有两个根。所以任意两个码字在九个位置中至少有七个不同。<bookmark mark='e'/>一般地，距离是 n 减 k 加一：恰好是第4章"
        "的 Singleton 界。同样长度和码率的码，没有能做得更好的。<bookmark mark='f'/>运算其实是模一个素数，一千零九，但这里每个值都比它小，所以你可以"
        "把它想象成一条普通的抛物线。",
    "Now damage the codeword.":
        "现在损坏这个码字。<bookmark mark='a'/>九个值里有三个到达时是错的，接收方不知道是哪三个。<bookmark mark='b'/>Lloyd Welch 和 Elwyn Berlekamp "
        "的方法引入一个未知的错误定位多项式 E，它恰好在坏点上为零。于是在每个点上，不论好坏，y 乘 E 都等于 f 乘 E；记 Q 为 f 乘 E，这就是一个线性"
        "方程组。<bookmark mark='c'/>解出来再用 Q 除以 E，就得回消息五、三、二，而 E 的根恰好是三个被损坏的位置。红点弹回到曲线上。<bookmark "
        "mark='d'/>九个值、三个未知，至多三个错误能被修好：冗余的一半。<bookmark mark='e'/>擦除更容易：丢掉任意六个值，剩下的三个就用拉格朗日插值"
        "确定这条抛物线。<bookmark mark='f'/>实际的解码器用更快的 Berlekamp-Massey 算法，再加上 Chien 搜索和 Forney 公式；我们的二维码解码器就是"
        "这样做的。",
    "Erasures are easier still.":
        "擦除还要更容易。<bookmark mark='a'/>假设九个值丢了六个，接收方知道是哪六个。<bookmark mark='b'/>只有一条二次曲线经过剩下的三个点，拉格朗日"
        "公式直接把它写出来：<bookmark mark='c'/>对幸存的点求和，每个点乘上一个在它自己那里为一、在其他点为零的多项式。<bookmark mark='d'/>模一千"
        "零九计算，得回五、三、二：消息，以及随之而来的每个丢失的值。<bookmark mark='e'/>所以 Reed-Solomon 码能修复的擦除数等于校验符号数，是未知"
        "错误的两倍。第7章和第13章正用到这一点。",
    "Reed-Solomon codes are everywhere.":
        "Reed-Solomon 码无处不在。<bookmark mark='a'/>光盘用两个交织的 RS 码，能扛住几千位长的划痕。旅行者号以来的深空任务把它和一个卷积码，第10章"
        "的那种，配成一对。二维码用它，RAID-6 阵列和第13章的存储系统也用它，还有调制解调器、数字电视和固态硬盘。<bookmark mark='b'/>原因是它的"
        "符号是字节：一串坏位只会损坏少数几个符号。<bookmark mark='c'/>而且它善用擦除：坏掉的磁盘或读不出的斑点，位置是已知的，每个这样的擦除只花"
        "一个校验符号，而不是两个。",
    # ------------------------------------------------------------------ Qr
    "Chapter seven. Our QR code.": "第7章。我们的二维码。",
    "Masahiro Hara's team at Denso Wave designed the QR code in 1994 to track car parts.":
        "1994年，电装公司原昌宏的团队为了追踪汽车零件，设计了二维码。我们的是版本二：二十五乘二十五个模块。<bookmark mark='a'/>三个定位方块让摄像头"
        "找到这个码和它的朝向。<bookmark mark='b'/>定时条纹和一个对齐方块，即使在弯曲的表面上也能恢复网格。<bookmark mark='c'/>十五个格式位记录纠错"
        "等级和掩码，存两份，并由一个小码保护。<bookmark mark='d'/>其余都是数据：四十四个字节按两列宽的之字形排布，再与八种掩码之一做异或，掩码的"
        "选择是为了避免大色块和像定位图案的花样。<bookmark mark='e'/>我们选了 Q 级：二十二字节的消息和二十二个 Reed-Solomon 校验字节，足以修复任意"
        "十一个错误字节，或者二十二个位置已知的缺失字节。<bookmark mark='f'/>我们的编码器对每种掩码都与一个标准库生成完全相同的模块，所以你的手机能"
        "读它。",
    "Here is where each of the forty-four bytes lives.":
        "这是四十四个字节各自所在的地方。<bookmark mark='a'/>每个字节占一块八个模块、两列宽的区域，从右下角开始在码上来回蛇行。<bookmark mark='b'/>"
        "前二十二个装消息：一个模式标记、长度、文本和填充。<bookmark mark='c'/>后二十二个是 Reed-Solomon 校验，用的是实践中的生成多项式形式：消息"
        "多项式上移之后，除以一个以 alpha 的前二十二次幂为根的多项式，把余数附在后面。<bookmark mark='d'/>所以整个码字在这二十二个点上为零。解码器"
        "就在那里求值：没出错时二十二个伴随式全为零，否则它们编码了字节在哪里、怎样被损坏。",
    "Here is the decoder working on the small scratch, step by step.":
        "这是解码器处理那道小划痕的过程，一步一步。<bookmark mark='a'/>它把读到的四十四个字节当作多项式，在 alpha 的二十二个幂上求值。干净的码给出"
        "全零；这些不是。<bookmark mark='b'/>Berlekamp-Massey 算法把伴随式变成一个错误定位多项式，这里是八次：解码器现在认为有八个字节错了。"
        "<bookmark mark='c'/>Chien 搜索逐个位置尝试，找到八个根，<bookmark mark='d'/>恰好就是被涂料改变的那八个字节。<bookmark mark='e'/>Forney "
        "公式给出每处的错误值，异或把它去掉。四十四个字节全部复原。",
    # ------------------------------------------------------------------ Crc
    "Chapter eight. Cyclic codes and CRCs.": "第8章。循环码与 CRC。",
    "Most of the time a network only needs to notice damage, and ask again.":
        "大多数时候，网络只需要发现损坏，然后重新索取。<bookmark mark='a'/>循环冗余校验把比特看作一个多项式的系数，系数是零或一。<bookmark mark='b'/>"
        "在消息后面补几个零，除以一个固定的生成多项式，这里是 x 的三次方加 x 加一。在这个域上做长除法，就是异或，没有借位。<bookmark mark='c'/>把"
        "消息连同余数一起发出去。现在整个字能被生成多项式整除。<bookmark mark='d'/>接收方再除一次；余数不为零，就说明有东西变了。<bookmark "
        "mark='e'/>在硬件里，这是一个移位寄存器，在生成多项式为一的地方放上异或抽头，正是第5部分的线性反馈移位寄存器，每个时钟吃进一位。<bookmark "
        "mark='f'/>三十二位的版本守护着每个以太网帧、每个 zip 文件和每张 PNG 图片。我们的实现在每个测试串上都与 zlib 的一致。",
    "In hardware the division is a shift register.":
        "在硬件里，这个除法是一个移位寄存器。<bookmark mark='a'/>三个触发器保存当前的余数，异或门放在生成多项式为一的位置。从顶端移出的那一位被反馈"
        "回这些门。<bookmark mark='b'/>把消息一个时钟一位地送进去。<bookmark mark='c'/>最后一位之后，寄存器里就是余数，一零零，与纸上的长除法一样。"
        "<bookmark mark='d'/>真实的网络芯片把同样的代数展开，每个时钟处理几十甚至几百位。",
    "What does a CRC catch?":
        "CRC 能抓住什么？<bookmark mark='a'/>收到的字与发出的字之间差一个错误多项式，只有生成多项式整除它时，损坏才会被漏掉。<bookmark mark='b'/>突发"
        "错误，即一串长度不超过校验位数的错误，是 x 的某次幂乘以一个次数更低的多项式，生成多项式永远除不尽它。我们的八位 CRC 抓住了我们试过的每一个"
        "长度不超过八的突发，每种长度三万个。<bookmark mark='c'/>长度九的突发大约每一百二十八次漏掉一次，随机的乱码每两百五十六次漏掉一次，与代数"
        "的预言完全一致。<bookmark mark='d'/>以太网的三十二位 CRC 能抓住每一个不超过三十二位的突发，随机损坏每四十亿次才漏一次。<bookmark mark='e'/>"
        "但它不是密码学哈希：任何人都能改掉消息再把 CRC 修好。第29部分会造出能抵御这种事的哈希。",
    # ------------------------------------------------------------------ Shannon
    "Chapter nine. Shannon's theorem.": "第9章。Shannon 定理。",
    "In 1948, two years before Hamming's paper, Claude Shannon had already settled the big question.":
        "1948年，比 Hamming 的论文早两年，Claude Shannon 已经解决了那个大问题。<bookmark mark='a'/>每个信道都有一个容量。在它之下，任何码率都有这样"
        "的码：只要足够长，错误概率可以要多小有多小。<bookmark mark='b'/>在它之上，没有码能行。<bookmark mark='c'/>所以噪声并不会像第1章的重复码"
        "暗示的那样，把码率逼向零：它只拿走一个固定的比例。对二元对称信道，容量是一减 p 的熵。每十位翻转一位时，信道的百分之五十三仍能以任意少的错误"
        "承载数据。<bookmark mark='d'/>熵是第21部分的不确定性度量：信道在每一位上要花这么多位去对付噪声。<bookmark mark='e'/>对比一下重复码，它要"
        "降到信道的百分之四，才能达到六百万分之一的错误。",
    "We can watch the theorem start to work.":
        "我们可以看着这个定理开始起作用。<bookmark mark='a'/>取码率二分之一的随机线性码，用一张表完美地解码，表里记着每个伴随式最可能对应的错误。"
        "<bookmark mark='b'/>在翻转百分之五、容量零点七一的信道上，码越长，块错误越低：从长度八时的百分之十一，降到二十八时的百分之五。<bookmark "
        "mark='c'/>在翻转百分之十五时，容量低于二分之一，错误反而上升。<bookmark mark='d'/>正好在容量处，它几乎不动。这些码长很小，所以趋势很温和，"
        "但它的方向就是 Shannon 定理。<bookmark mark='e'/>而这里就是那个花了五十年的难点：解码一个随机码需要一张有二的 n 减 k 次方项的表。Shannon "
        "证明了好码存在。找到能快速解码的码，是后来的全部故事。",
    "Shannon's argument is a counting argument.":
        "Shannon 的论证是一个计数论证。<bookmark mark='a'/>发送 n 位；大约 p n 位会翻转，所以收到的字落在以发送字为中心、半径 p n 的球面附近。"
        "<bookmark mark='b'/>那个球面上大约有二的 n H(p) 次方个字，也就是人工智能，从零搭建第一部分里的典型错误。<bookmark mark='c'/>现在完全随机地"
        "选二的 n R 次方个码字，把收到的字解码为球面包含它的那个码字。<bookmark mark='d'/>另一个码字也落进这个球的概率大约是二的负 n 乘 C 减 R 次方。"
        "<bookmark mark='e'/>码率低于容量时，它就趋于零，这是对随机码取平均的结果，所以至少有一个码有这么好。<bookmark mark='f'/>逆定理用的是 Fano "
        "不等式：没有码能推过超出容量的信息。<bookmark mark='g'/>这个证明什么也没构造。达到容量的实用码，也就是接下来三章的码，又花了四十五年。",
    # ------------------------------------------------------------------ Viterbi
    "Chapter ten. Convolutional codes and the Viterbi algorithm.": "第10章。卷积码与 Viterbi 算法。",
    "Hamming and Reed-Solomon codes work on fixed blocks.":
        "汉明码和 Reed-Solomon 码处理固定的块。Peter Elias 1955年的卷积码处理的是流。<bookmark mark='a'/>每个输入位移进一个小寄存器，寄存器的两个"
        "奇偶位输出：码率二分之一。这条消息，一零一一零零，产生这些位对。<bookmark mark='b'/>寄存器有四个状态，把它们随时间画出来就是一张网格图："
        "每条可能的消息都是穿过它的一条路径。<bookmark mark='c'/>解码就是找出输出最接近收到内容的那条路径。Andrew Viterbi 在1967年看出，每一步只需"
        "为每个状态保留进入它的最好路径；在某个状态上输掉的路径，以后永远赢不了。<bookmark mark='d'/>这就是动态规划，第19部分的思想：每一位八次比较，"
        "不论消息多长。",
    "We sent twenty thousand random bits through the code at each noise level.":
        "在每个噪声水平上，我们让两万个随机位通过这个码。<bookmark mark='a'/>信道翻转百分之二的位时，Viterbi 解码器每一万个数据位只留下大约六个半"
        "错误，而不是两百个。在百分之零点五时，一个也没有。<bookmark mark='b'/>真实系统用六十四个状态的寄存器，并用软判决：接收方传递的是它对每一位"
        "有多确信，而不只是一个零或一。<bookmark mark='c'/>David Forney 在1966年展示了怎样组合码：内层一个卷积码，外层一个 Reed-Solomon 码，用来"
        "清理 Viterbi 解码器留下的短串错误。<bookmark mark='d'/>这一组合飞上了旅行者号，而卷积码支撑过 GSM、早期的 Wi-Fi 和 4G 的控制信道。",
    # ------------------------------------------------------------------ Ldpc
    "Chapter eleven. LDPC codes and belief propagation.": "第11章。LDPC 码与置信传播。",
    "In his 1960 thesis Robert Gallager proposed codes defined by sparse parity checks:":
        "Robert Gallager 在1960年的博士论文里提出了由稀疏奇偶校验定义的码：每一位只参与三个校验，每个校验只涉及六位。<bookmark mark='a'/>把比特画在"
        "一边，校验画在另一边，某位参与某个校验就连一条线，就像 Michael Tanner 在1981年做的那样。<bookmark mark='b'/>解码沿着这些边传递消息。每一位"
        "根据信道和其他校验，告诉它的校验自己是一的可能性有多大。<bookmark mark='c'/>每个校验根据它看到的其他位，回复这一位应该是什么。<bookmark "
        "mark='d'/>反复进行，直到每个校验都满足。这就是置信传播，人工智能，从零搭建第七部分里的消息传递；在稀疏图上，每一轮的时间与码长成正比。",
    "Here is the decoder at work on one block of our code.":
        "这是解码器处理我们的码的一个块的过程。<bookmark mark='a'/>在百分之七的噪声下，三百四十二位到达时被翻转了。一轮又一轮，置信越来越明确，错误"
        "渐渐消融：十四轮之后一个不剩。<bookmark mark='b'/>在百分之九时，四百三十二位被翻转，解码器卡在三百个左右，不论运行多久。<bookmark mark='c'/>"
        "但它知道：有些奇偶校验仍不满足，所以失败的块会被报告出来，而不是悄悄放行。",
    "We built a design-rate-one-half code": "我们搭建了长度四千八百、设计码率为二分之一的码，用有预算限制的交换尝试消除四环，并在每个噪声点测试一百个块。解码器在所有校验通过或迭代预算耗尽时停止；错误的合法码字也计为失败。<bookmark mark='a'/>在较低的采样噪声下，一百个块都正确恢复；噪声提高后几乎都失败，这就是瀑布。<bookmark mark='b'/>Richardson 和 Urbanke 的密度演化给这类长码预测的阈值约为百分之八点四。我们的小规模有限实验并不能证明这个阈值。这一码率的 Shannon 极限约为百分之十一。<bookmark mark='c'/>擦除信道上，密度演化是一行递推，数值迭代给出约零点四二九四，而容量极限是二分之一。<bookmark mark='d'/>使用不规则度分布可以缩小差距。2001年，Chung、Forney、Richardson 和 Urbanke 设计了距 Shannon 极限仅约零点零零四五分贝的码。",
    "The history is strange.":
        "这段历史很奇特。<bookmark mark='a'/>Gallager 的码需要的计算量超出了1960年代硬件的能力，于是被遗忘了三十年。<bookmark mark='b'/>1993年，"
        "Claude Berrou、Alain Glavieux 和 Punya Thitimajshima 提出了 Turbo 码：两个卷积码，其中一个吃进打乱过的数据副本，解码时来回交换置信。"
        "<bookmark mark='c'/>他们声称性能离 Shannon 极限只差零点几个分贝，许多听众以为是弄错了。并没有错，而那个解码器后来被证明就是置信传播。"
        "<bookmark mark='d'/>1996年，David MacKay 和 Radford Neal 重新发现了 Gallager 的码，发现它们同样出色。<bookmark mark='e'/>如今 LDPC 码支撑"
        "着 Wi-Fi、卫星电视、万兆以太网、5G 数据信道和固态硬盘里的闪存。<bookmark mark='f'/>Turbo 码承载过 3G 和 4G，以及2000年以来航天器的数据。",
    # ------------------------------------------------------------------ Polar
    "Chapter twelve. Polar codes.": "第12章。极化码。",
    "Here is Arıkan's construction for eight bits.":
        "这是 Arıkan 对八位的构造。<bookmark mark='a'/>同一个步骤做三级：把下面的线异或进上面的线，先跨两半，再跨四分之一，最后在相邻之间。<bookmark "
        "mark='b'/>解码按顺序处理各个输入，每个都用到前面的结果，所以每个输入看到一条属于自己的信道。<bookmark mark='c'/>从一个丢一半比特的擦除信道"
        "出发，这八条信道已经天差地别：第一条几乎总被擦除，最后一条几乎从不。<bookmark mark='d'/>所以把数据放在最好的四条信道上，其余四条冻结为零，"
        "收发双方都知道。",
    "In 2009 Erdal Arıkan found a code that provably reaches capacity,":
        "2009年，Erdal Arıkan 找到了一种可证明达到容量的码，解码器和排序一样便宜。<bookmark mark='a'/>从一个一半时间擦除每一位的信道出发。<bookmark "
        "mark='b'/>用它两次，发送 u 一异或 u 二，以及 u 二。先解码 u 一：它需要两个输出，所以它看到一条更差的信道，擦除概率是二 epsilon 减 epsilon "
        "平方。再在已知 u 一的情况下解码 u 二：它有两次机会，所以看到一条更好的信道，epsilon 平方。<bookmark mark='c'/>一遍又一遍地做。每翻一倍，"
        "信道就更加分化：这里是直到六十四条时全部信道的擦除概率。<bookmark mark='d'/>到一千零二十四条信道时，已有三分之一近乎完美，三分之一近乎无用，"
        "中间的还在不断缩小。<bookmark mark='e'/>总容量始终不变，所以变得完美的比例恰好趋于容量。把数据放在好的上面，把坏的冻结为零。",
    "Decoding follows the construction.":
        "解码沿着构造进行。<bookmark mark='a'/>逐位作决定，每一步使用此前的决定，时间为 N 乘 log N。<bookmark mark='b'/>我们在二元对称信道上测试二分之一码率的极化码，用基于擦除信道的可靠性排序选择冻结位，并采用最小和近似逐次消除解码。这些有限实验不是容量定理的证明。远低于容量时长码错误较少，接近容量时两者都会失败。<bookmark mark='c'/>实际短码通常采用更强的列表解码。Tal 与 Vardy 保留若干候选路径，再用 CRC 辅助挑选。<bookmark mark='d'/>2016年，5G 标准组织选用极化码传控制信息、LDPC 码传数据；从 Arıkan 的论文到数十亿部手机，大约用了十年。",
    # ------------------------------------------------------------------ Storage
    "Chapter thirteen. Codes for storage.": "第13章。存储用的码。",
    "Storage is the erasure channel:":
        "存储就是擦除信道：坏掉的磁盘，大家都知道它坏了。<bookmark mark='a'/>RAID-5 加一块磁盘，逐字节存放其余所有磁盘的异或，所以任何一块坏掉都能"
        "重建。<bookmark mark='b'/>RAID-6 再加一块校验盘，是第5章那个域里的加权和，每块磁盘用 g 的不同次幂。<bookmark mark='c'/>如果两块磁盘坏掉，"
        "每个字节位置给出两个方程、两个未知数，而域让我们能解出它们。<bookmark mark='d'/>我们把两块丢失的磁盘精确地重建了。<bookmark mark='e'/>这是一个"
        "有两个校验符号的 Reed-Solomon 码，横跨各磁盘来读；Linux 按照 Peter Anvin 的方式这样实现它。",
    "At data-centre scale, machines fail every day.":
        "在数据中心的规模上，机器每天都在坏。<bookmark mark='a'/>简单的防御是每样东西存三份，磁盘数变成三倍。<bookmark mark='b'/>一个把每块数据分成十份、"
        "再加四个校验的 Reed-Solomon 码，能扛住任意四份丢失，只用一点四倍的空间。Facebook 的 f4 温存储和 Hadoop 的文件系统用的正是这个。<bookmark "
        "mark='c'/>代价在修复：重建丢失的一份，要通过网络读取另外十份。<bookmark mark='d'/>微软的 Azure 存储多加一点校验，每个六份的本地组一个，所以"
        "常见的单份修复只需读六份。<bookmark mark='e'/>在给定存储量下，修复时最少要读多少，自成了一个研究领域。",
    "One more storage and broadcast trick.":
        "再来一个存储和广播的技巧。<bookmark mark='a'/>Michael Luby 2002年的 LT 码，让每个输出块是随机一小撮源块的异或。<bookmark mark='b'/>发送方"
        "可以像喷泉一样永远产生输出，接收方只要收集到足够多，从任何来源、按任何顺序，到了哪些算哪些。<bookmark mark='c'/>解码靠剥离：只含一个未知源块"
        "的输出就揭示了它，把它代入各处，如此反复。<bookmark mark='d'/>用 Luby 的鲁棒孤波度分布，一百个源块我们需要多出大约百分之三十的块，一千个要"
        "百分之十八，一万个要百分之九。<bookmark mark='e'/>Amin Shokrollahi 的 Raptor 码加了一个预编码，把开销降到百分之几；它们承载着移动网络中的"
        "广播视频和多媒体。",
    # ------------------------------------------------------------------ Frontier
    "Chapter fourteen. The frontier:": "第14章。前沿：容量与局部性。",
    "Sometimes you need one bit of a huge encoded file, not all of it.":
        "有时你只需要一个巨大编码文件里的一位，而不是全部。<bookmark mark='a'/>Hadamard 码存储消息的每一种奇偶。要得到第 i 位，就在一个随机位置 a "
        "和把 a 的第 i 位翻转后的位置各读一次码字；两者的异或就是这一位。<bookmark mark='b'/>两次读取各自落在一个均匀随机的位置上，所以如果有 delta "
        "比例被损坏，答案正确的概率至少是一减二 delta。我们的测量值正好略高于这条线，而对十五对读取取多数几乎总是对的。<bookmark mark='c'/>这是一种"
        "局部可解码码，第27部分线性性测试的近亲。<bookmark mark='d'/>代价是长度：k 位要二的 k 次方个位置。在常数噪声和成功率要求下，二元两查询码必须具有指数长度。三查询码的最优长度仍未知，上下界差距巨大。",
    "Two linked breakthroughs came in 2021.":
        "2021年出现了两项相互关联的突破。<bookmark mark='a'/>局部可测试码让你只读几个随机符号，就能判断一个字是码字，还是离每个码字都很远。<bookmark "
        "mark='b'/>几十年来，没人知道这样的码能否同时具有常数码率和常数相对距离，也就是所谓的 c 立方码。<bookmark mark='c'/>Irit Dinur、Shai Evra、"
        "Ron Livne、Alexander Lubotzky 和 Shahar Mozes 造出了它们，Pavel Panteleev 和 Gleb Kalachev 也独立地造出了，用的是高维扩展图。<bookmark "
        "mark='d'/>Panteleev 和 Kalachev 的构造还给出了第一批好的量子 LDPC 码，回答了一个二十年的老问题。<bookmark mark='e'/>没有纠错，量子计算机"
        "根本无法工作，第53部分会讲到。<bookmark mark='f'/>而局部可测试码，正是第27部分的 PCP 定理的原料。",
    "Six open problems.":
        "六个未解问题。<bookmark mark='a'/>是否有长的二元码能胜过 Gilbert 和 Varshamov 的随机码。<bookmark mark='b'/>在那个界和线性规划界之间，真相"
        "在哪里。<bookmark mark='c'/>是否有任何显式构造能哪怕追平随机码。<bookmark mark='d'/>只读三个符号的局部可解码码最短能有多短。<bookmark "
        "mark='e'/>快速解码器在短码长下能多接近容量，这对控制消息和物联网很重要。<bookmark mark='f'/>以及 Reed-Muller 码能否用高效的解码器达到容量，"
        "而不只是原则上可以。<bookmark mark='g'/>这一部分的研究题取第五个问题的一个小而可计算的情形。",
    # ------------------------------------------------------------------ Outro
    "What we built in this part.":
        "这一部分我们搭建了什么。有噪信道和重复码。汉明距离，以及伴随式能说出坏位的汉明码。任何码能好到什么程度的界，以及被逐一列举的完美 Golay 码。"
        "字节的域，用 Berlekamp 和 Welch 的方法解码的 Reed-Solomon 码，以及我们自己的二维码，被三种方式划伤。用第5部分的移位寄存器搭成的 CRC。在随机码"
        "上看到的 Shannon 定理。以及达到他的极限的那些码：Viterbi 的网格图、LDPC 的瀑布和极化。",
    "Where this comes back.":
        "这些内容在哪里再次出现。第29部分搭建 AES，它的 S 盒就是字节域中的求逆。第30部分的秘密共享，用的正是一个 Reed-Solomon 码来拆分密钥。第34部分"
        "把 RAID 和校验和放进文件系统，第36部分给每个以太网帧加上 CRC，第45部分计算纠删编码的云存储能存活多久。而第53部分需要编码，量子计算机才能"
        "工作。",
    "In practice.":
        "实践中。处处检测错误，用 CRC 或校验和，失败就重试。在重试不可能或太慢的地方纠正错误：内存、深空、广播。优先利用擦除：如果你知道缺了什么，"
        "码能修复两倍的量。修复必须快时选复制，存储成本为主时选纠删码。并且使用经过测试的库：这些运算很容易出微妙的错，这也是为什么我们拿自己的实现"
        "与 zlib 和一个二维码库对照。",
    "Six problems, with full solutions in the part's notes.":
        "六道习题，完整解答在本部分的笔记里。可以在任何一题上暂停。第五题是动手题：用本部分的函数做一个更小的二维码，再用你的手机读出来。最后一题标了"
        "星号，是研究题：它的答案还不知道，笔记里写了从哪里入手。",
    "Next time: secrets.":
        "下一次：秘密。这一部分的码对抗的是随机噪声。第29部分面对的是一个对手。从频率分析和恩尼格玛机，到 Shannon 的完美保密，再到从零搭建的 AES，"
        "建在同一个字节域上，配上让它能安全使用的工作模式、哈希和消息认证码。第29部分，秘密。",
    "The books and papers this part follows are on screen and in the notes.":
        "这一部分所依据的书籍和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
