"""Chinese narration for cs29: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第29部分：秘密"

CHAPTERS = {
    "Hook": "两千年的秘密",
    "Substitution": "1. 替换密码与频率分析",
    "Vigenere": "2. 维吉尼亚密码与重合指数",
    "Enigma": "3. Enigma",
    "Perfect": "4. 完美保密",
    "Definitions": "5. 安全意味着什么",
    "Prg": "6. 伪随机生成器",
    "Prf": "7. 伪随机函数与伪随机置换",
    "Aes": "8. AES",
    "Avalanche": "9. 雪崩",
    "Modes": "10. 工作模式",
    "Integrity": "11. 完整性",
    "Hashes": "12. 哈希函数",
    "HashUses": "13. 哈希的用途",
    "Cryptanalysis": "14. 密码分析",
    "SideChannels": "15. 侧信道与糟糕的随机数",
    "Frontier": "16. 前沿：证明、量子与轻量级密码",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Drop an egg and it breaks. That takes no skill at all. Now put it back together.":
        "把鸡蛋掉在地上，它就碎了，一点本事都不用。现在把它拼回去。<bookmark mark='a'/>世界上到处都是做起来容易、还原起来难的事。<bookmark mark='b'/>你手机里的每个秘密，都寄托在一个希望上：算术里也有“鸡蛋”，也就是谁都会算、却谁也倒不回去的运算。<bookmark mark='c'/>我们相信有。我们每秒都在用。可从来没人证明过哪怕有一个存在。",
    # ------------------------------------------------------------------ the opening
    "There's a door with a keypad, and a code only the staff know. Ten buttons, and thousands of codes to try.":
        "一扇门上有键盘，密码只有员工知道。十个按键，要试的密码成千上万。<bookmark mark='a'/>可是看看那些按键。四个亮闪闪的，其余都落了灰。<bookmark mark='b'/>你没做任何数学，就只剩二十几种可能了。<bookmark mark='c'/>锁本身没有一点问题。是按键说漏了嘴。计算机也有这种磨亮的按键。",
    # ------------------------------------------------------------------ the opening
    "Somebody gives you a die and swears it's fair. You roll it, and get a six. That tells you nothing.":
        "有人给你一颗骰子，发誓它是公平的。你掷了一次，是六。这说明不了什么。<bookmark mark='a'/>掷十次，还是说不准。<bookmark mark='b'/>可要是你有耐心掷五千次，而六总是多出那么一点点，你就知道了。<bookmark mark='c'/>破译密码的人就是这样工作的。他们寻找某件比应有的次数稍多一点的事，然后耐心等待。",
    # ------------------------------------------------------------------ the opening
    "You've forgotten your password, so you click the link, and a minute later the site sends it to you. There it is, in plain letters. How helpful!":
        "你忘了密码，点了链接，一分钟后网站把它发给了你，清清楚楚写在那里。真贴心！<bookmark mark='a'/>可是想想这意味着什么。他们把它存着。它就躺在一张名单里，挨着所有人的密码。<bookmark mark='b'/>只要一个倒霉的夜晚，一个小偷，整张名单就没了。<bookmark mark='c'/>谨慎的网站没法告诉你密码，因为它自己也不知道。那它是怎么放你进来的？",
    # ------------------------------------------------------------------ the opening
    "How many people do you need in a room before two of them probably share a birthday? Most people say: a hundred, or more. It's twenty-three.":
        "屋里要有多少人，才很可能有两个人同一天生日？多数人会说一百，或者更多。答案是二十三。<bookmark mark='a'/>你找的不是和你同一天的人。任意一对都行，而二十三个人能凑成二百五十三对。<bookmark mark='b'/>计算机也给每个文件一个“生日”：一个从内容算出来的短短的数。<bookmark mark='c'/>要多少个文件，才会有两个撞上？骗子拿到这样一对，又能做什么？",
    # ------------------------------------------------------------------ the opening
    "For centuries people closed their letters with a blob of hot wax and pressed a ring into it. Wax doesn't hide anything. You can hold the paper up to the light.":
        "几百年来，人们用一滴热蜡封信，再用戒指压上印。蜡什么也藏不住，把纸举到光下就行。<bookmark mark='a'/>它告诉你的是：从那以后没人打开过这封信。<bookmark mark='b'/>所以这里有两件不同的事：保守秘密，以及证明没人动过。<bookmark mark='c'/>搭建安全系统的人总把它们混为一谈，而这可能让你损失一大笔钱。",
    # ------------------------------------------------------------------ the opening
    "You have a code that works on one postcard at a time, and a long letter to send. So you cut it into postcards.":
        "你有一种密码，一次只能处理一张明信片，可你要寄的是一封长信。于是你把它拆成一张张明信片。<bookmark mark='a'/>有两张内容恰好一样，加密后看起来也一样。邮局里谁都看得出来。<bookmark mark='b'/>接着，你的朋友好心回信说：对不起，第三张看不懂。<bookmark mark='c'/>这只是礼貌而已。它会不会把整封信都泄露出去？",
    # ------------------------------------------------------------------ the opening
    "You know the scene. The burglar puts an ear to the safe and turns the dial, very slowly. Click. That's one number right.":
        "这个场面你一定见过。窃贼把耳朵贴在保险箱上，很慢很慢地转动拨盘。咔哒。第一个数字对了。<bookmark mark='a'/>咔哒。第二个。再来三个，门就开了。<bookmark mark='b'/>保险箱够结实。它错就错在说了一句：差一点。<bookmark mark='c'/>好的密码从不这样。密钥错一位，结果看上去应该和全错一样糟。",
    # ------------------------------------------------------------------ the opening
    "A baker puts one drop of red into a big lump of white dough. Stretch it, fold it, turn it, and do that again.":
        "面包师往一大团白面里滴了一滴红色。拉一拉，折一折，转个方向，再来一遍。<bookmark mark='a'/>几轮之后，那一滴不见了，只剩粉红色。<bookmark mark='b'/>谁也没法从面团里把那一滴取出来。<bookmark mark='c'/>密码必须搅得和面包师一样彻底，可是，只要你有钥匙，它又必须能一点不差地还原。",
    # ------------------------------------------------------------------ the opening
    "You need a different password for every website, and you can only remember one.":
        "每个网站都要用不同的密码，而你只记得住一个。<bookmark mark='a'/>假设你有一台小机器。把你唯一的秘密和网站的名字给它，它就印出一串乱七八糟的字母。同一个网站，每次都是同一串。<bookmark mark='b'/>就算有人见过其中一百串，也猜不出下一串。<bookmark mark='c'/>这样你什么都不用存。这种机器造得出来吗？",
    # ------------------------------------------------------------------ the opening
    "A teacher asks half the class to toss a coin two hundred times and write down what comes up. The other half just make it up. Then the teacher walks round, and nearly always knows who cheated.":
        "老师让半个班抛两百次硬币，把结果写下来。另外半个班直接编。然后老师走一圈，几乎总能看出谁在作弊。<bookmark mark='a'/>真硬币时不时会连出六七个正面。没人敢这么编。<bookmark mark='b'/>所以，就算努力去装，看起来随机也很难。<bookmark mark='c'/>一台从不抛硬币的机器，怎么能骗过所有的检验？",
    # ------------------------------------------------------------------ the opening
    "A man sells you a lock. Nobody has ever opened it, he says.":
        "有人卖给你一把锁。他说，从来没人打开过。<bookmark mark='a'/>好，可是谁试过？试了多久？非得打开才算，还是感觉到一根弹子动了就算？<bookmark mark='b'/>于是你提出条件：谁都可以把锁拿去，想研究多久就多久，还能在一百把同样的锁上练手。只要能知道里面的一丁点东西，就退钱。<bookmark mark='c'/>这下，承诺才算有了意思。",
    # ------------------------------------------------------------------ the opening
    "I'm thinking of a number from nought to nine. I add a secret number, picked by a fair spinner, and tell you only the last digit. It's seven.":
        "我心里想着一个零到九的数。我加上一个由公平转盘选出的秘密数，只告诉你最后一位：七。<bookmark mark='a'/>那我想的是几？可能是三，如果转盘是四。可能是九，如果转盘是八。<bookmark mark='b'/>每个数都说得通，而且一样说得通。<bookmark mark='c'/>你想一千年也没用。可是，这样的秘密要付出什么代价？",
    # ------------------------------------------------------------------ the opening
    "You press the letter A, and a lamp lights up under Q. Press A again, and this time it's T. The machine has rewired itself in between.":
        "你按下字母A，Q下面的灯亮了。再按一次A，这回是T。两次之间，机器自己重新接了线。<bookmark mark='a'/>制造者对一点很得意：不管你按什么，出来的绝不会是同一个字母。<bookmark mark='b'/>听起来很有道理。谁会想要一种让字母原样不动的密码呢？<bookmark mark='c'/>其实，这是送给破译者的一份礼物。",
    # ------------------------------------------------------------------ the opening
    "Seven friends write a secret letter together. Each has an alphabet of their own, and they take turns, one letter each, round and round.":
        "七个朋友一起写一封密信。每个人有自己的字母表，大家轮流写，一人一个字母，一圈又一圈。<bookmark mark='a'/>现在同一个字母会有七种写法，所以数字母什么也数不出来。<bookmark mark='b'/>可是第一个朋友写的是第一个、第八个、第十五个字母。<bookmark mark='c'/>要是你知道一共有几个朋友就好了。",
    # ------------------------------------------------------------------ the opening
    "Two girls pass notes in class. They've swapped every letter for a little drawing: a star, a moon, a fish. The teacher picks one up and can't read a word.":
        "两个女孩在课上传纸条。她们把每个字母都换成小图：星星、月亮、鱼。老师捡起一张，一个字也看不懂。<bookmark mark='a'/>可是几乎每个词里都有一颗星星。<bookmark mark='b'/>还有一条鱼总是单独出现，两边都是空格。在英语里，只有两个字母会这样。<bookmark mark='c'/>到课间，老师已经在笑她们的笑话了。是什么出卖了她们？",
    # ------------------------------------------------------------------ the opening
    "Next time, public keys. So far both sides already had the same key.":
        "下一部，讲公钥。到目前为止，双方手里都已经有同一把密钥。<bookmark mark='a'/>可是两个陌生人怎么当着所有人的面商定一把？这就是 Diffie 和 Hellman 的交换。<bookmark mark='b'/>我们从零搭起RSA，<bookmark mark='c'/>再到椭圆曲线，<bookmark mark='d'/>然后让我们的两台机器秘密地握手，就像你的浏览器那样。<bookmark mark='e'/>最后看看，什么东西有望扛过量子计算机。",
    # ------------------------------------------------------------------ the opening
    "If you build things, here's the short version. Don't invent your own cipher. Use the ready-made tools that encrypt and seal in one go. Never use a starting number twice. Store passwords with Argon2 or scrypt, and a different salt for everyone. Compare seals with the function made for it. And take randomness only from the operating system.":
        "如果你是动手做东西的人，要点是这些。别自己发明密码。用现成的、一次就完成加密和封印的工具。起始数绝不用第二次。用 Argon2 或 scrypt 存密码，每个人的盐都不同。比较封印，就用专门的函数。随机性只从操作系统取。",
    # ------------------------------------------------------------------ the opening
    "You'll meet all this again. In Part 30 two of our machines set up a secure web connection, with these very tools. In Part 34 a hash tree guards every block on a disk. Blockchains, in Part 38, are chains of hashes, and in Part 41 git names everything by its hash. And Part 55 comes back to passwords, and to what may replace them.":
        "这些你都还会遇到。第30部分，我们的两台机器建立一条安全的网页连接，用的就是这些工具。第34部分，一棵哈希树守护硬盘上的每一块。第38部分的区块链就是哈希的链条，第41部分里 git 用哈希给一切命名。第55部分会回到密码，以及可能取代它们的东西。",
    # ------------------------------------------------------------------ the opening
    "We started with schoolgirls' notes. Substitution ciphers fall to anyone who counts, and so does the keyword, once you know its length. Enigma, simulated, fell to loops that no cable can change. Shannon's perfect secrecy works, and costs too much. Pseudorandom generators fake it well enough, and Feistel's rounds can always be undone. AES from scratch gave the same bytes as the standard, and the seals keep it honest. And hash functions, with all the ways things really break: a lopsided swap, a slow answer, and a key that was never random.":
        "我们从女学生的纸条讲起。替换密码挡不住肯数数的人，密钥词也一样，只要知道它有多长。我们模拟的恩尼格玛，败给了任何接线都改变不了的圈。香农的完美保密行得通，只是太贵。伪随机生成器装得够像，Feistel 的轮次总能还原。从零搭起的AES给出了和标准一样的字节，封印让它老老实实。还有哈希函数，以及事情真正出错的各种方式：一次偏心的替换，一个慢了的回答，和一把从来不随机的密钥。",
    # ------------------------------------------------------------------ the opening
    "What about quantum computers? A big one would break the codes in the next film. These ones hold up better.":
        "那量子计算机呢？一台够大的会攻破下一部影片里的密码。这里的这些更扛得住。<bookmark mark='a'/>Lov Grover 的方法搜遍所有密钥，大约只用平方根那么多时间。<bookmark mark='b'/>可这活儿分不开。一千台机器并不会快一千倍，只快大约三十倍。<bookmark mark='c'/>所以短密钥的AES仍被认为够用，而要保密几十年的东西，谨慎的做法是用长密钥。<bookmark mark='d'/>Daniel Simon 有个更奇怪的想法，能找出隐藏的节奏。2010年以来，人们用它攻破了好几种设计，其中就有 GCM 里的封印。<bookmark mark='e'/>但有个前提。攻击者得让你的机器同时处理许多输入，处在量子叠加里，而网站服务器绝不会这么做。<bookmark mark='f'/>哪些设计连那种情况也扛得住，至今还没有答案。",
    # ------------------------------------------------------------------ the opening
    "Suppose just one egg exists: one sum that's easy to do and hard to undo.":
        "假设只有一个“鸡蛋”存在：一种算起来容易、倒回去难的运算。<bookmark mark='a'/>那么这部影片里的一切都能用它造出来：假硬币、密码、封印，甚至签名。反过来也对，因为它们每一样里都藏着一个鸡蛋。Russell Impagliazzo 把那个世界叫做 Minicrypt。<bookmark mark='b'/>可是证明有一个存在，也就证明了P不等于NP。所以别指望很快。<bookmark mark='c'/>2020年，Yanyi Liu 和 Rafael Pass 发现了一件出人意料的事。鸡蛋存在，恰好等价于这件事平均来说有那么一点难：说出一个字符串能被压缩到多短，而解压的程序不许跑太久。<bookmark mark='d'/>而你真正在用的密码根本不是这样造的。AES只是把东西搅乱，我们知道的只是还没人攻破它。",
    # ------------------------------------------------------------------ the opening
    "Sometimes the key was never secret at all.":
        "有时候，密钥从来就不是秘密。<bookmark mark='a'/>2006年，Debian Linux 的一位维护者顺手清掉了一条警告。这也删掉了把随机性搅进密钥生成器的那一行。剩下的只有系统给每个运行中程序的编号：最多三万二千七百六十七种。<bookmark mark='b'/>两年里，Debian 和 Ubuntu 上生成的每把密钥都出自一张短名单，攻击者只要把名单造出来就行。<bookmark mark='c'/>这是缩小版：一把像模像样的AES密钥，却从这样一个编号开始。我们挨个试，试到两万三千次就找到了。这把密钥看着有一百二十八位，其实只值十五位。<bookmark mark='d'/>也可以是故意的。2006年的一个标准生成器叫 Dual EC，里面有两个没人解释来历的数。谁知道它们的关系，谁就能预测一切。它在2014年被撤回。<bookmark mark='e'/>所以随机数只向操作系统要，别处都不要。",
    # ------------------------------------------------------------------ the opening
    "The next shiny button is memory.":
        "下一个磨亮的按键是内存。<bookmark mark='a'/>快速的AES程序会查表，而查哪里取决于密钥。处理器把最近用过的那块表放在手边的缓存里。<bookmark mark='b'/>同一台机器上，攻击者的程序先布置好缓存，让AES运行，再给自己的内存访问计时。有一块表现不一样：就是AES用过的那块。<bookmark mark='c'/>如果你知道消息，这就泄露了一个密钥字节的前一半。后面几轮给出其余部分。<bookmark mark='d'/>2005和2006年，先是 Daniel Bernstein，然后是 Dag Arne Osvik、Adi Shamir 和 Eran Tromer，都这样拿到了完整的AES密钥。2018年的 Spectre 攻击也是用同样的方式读取秘密的。<bookmark mark='e'/>所以，让硬件来做AES，或者写出访问位置绝不取决于密钥的代码。<bookmark mark='f'/>至于智能卡，你甚至能从它耗多少电里读出密钥。",
    # ------------------------------------------------------------------ the opening
    "Here's a shiny button in a computer: time.":
        "计算机里的一个磨亮的按键，就是时间。<bookmark mark='a'/>服务器要检查封印。最自然的办法是逐个字节比，遇到第一个错的就停。<bookmark mark='b'/>所以，开头对的猜测，被拒绝得会稍慢一点。我们量过了。具体数字要看你的机器。<bookmark mark='c'/>如果你量得够准，就能一个字节一个字节地找出封印。那是十六乘二百五十六次猜测，不再是不可能的数字。现实中，每一次都得重复许多遍，再取平均。<bookmark mark='d'/>解药是第二个循环。它总是看完每个字节，才说是或否。1996年，Paul Kocher 证明，连著名的公钥系统也会通过时间泄密。所以别自己写，用现成的比较函数。",
    # ------------------------------------------------------------------ the opening
    "Here's a tempting idea. <bookmark mark='a'/> If your key is too short, why not encrypt twice, with two keys? With our little cipher, would two keys of sixteen bits be as good as one of thirty-two? <bookmark mark='b'/> No. Take one message and its ciphertext. Encrypt the message with every first key, and write down the results. Then decrypt the ciphertext with every second key, and look for a match in the middle. Whitfield Diffie and Martin Hellman pointed this out in 1977. It costs a hundred and thirty-one thousand steps, and not four billion. <bookmark mark='c'/> With a second message to check, two pairs of keys are left: the real one, and an impostor that happens to fit. A third would settle it. <bookmark mark='d'/> So banks had to go to three rounds of DES. They kept it for decades, until the standards institute finally retired it in 2023.":
        "这里有个诱人的想法。<bookmark mark='a'/>密钥太短，为什么不用两把密钥加密两次？在我们的小密码里，两把十六位的密钥，抵得上一把三十二位的吗？<bookmark mark='b'/>抵不上。取一条消息和它的密文。用每一把可能的第一密钥加密消息，把结果记下来。再用每一把第二密钥解密密文，看哪里在中间碰头。Whitfield Diffie 和 Martin Hellman 在1977年指出了这点。只要十三万一千步，而不是四十亿步。<bookmark mark='c'/>再用第二条消息核对，剩下两对密钥：真的那对，和恰好说得通的冒牌货。第三条就能分出来。<bookmark mark='d'/>所以银行只好把DES做三遍。他们用了几十年，直到2023年标准机构才终于让它退役。",
    # ------------------------------------------------------------------ the opening
    "Now we use it. We take five thousand pairs with that difference, and encrypt them under a key we don't know.":
        "现在来用它。取五千对带有这种差别的消息，用一把我们不知道的密钥加密。<bookmark mark='a'/>猜密钥的八位。用你的猜测撤销最后一次替换，数一数有多少对显出预期的差别。<bookmark mark='b'/>猜对时，是一百四十六对。错的里面最好的也只有八十对。<bookmark mark='c'/>三分之一秒，你就有了八位。其余的照样来。<bookmark mark='d'/>IBM 设计DES的人1974年就知道这个，并做了防护。过了二十年他们才说出来。<bookmark mark='e'/>Mitsuru Matsui 找到了这种攻击的一个近亲，它寻找的是偏向一边的位之和，并用它攻破了DES。<bookmark mark='f'/>AES设计时把两者都考虑到了。任何穿过四轮的踪迹都至少要闯过二十五次替换，机会不超过2的150次方分之一。",
    # ------------------------------------------------------------------ the opening
    "We'll look for that loaded die in a small cipher made for teaching, by Howard Heys.":
        "我们要在一个小小的教学密码里找那颗灌了铅的骰子，它是 Howard Heys 设计的。<bookmark mark='a'/>十六位，四轮：混进密钥，每四位替换一次，再交叉接线。<bookmark mark='b'/>1990年，Eli Biham 和 Adi Shamir 发表了这个窍门。别盯着一条消息，盯着两条消息的差别。混进密钥根本不会改变差别。只有替换会，而替换并不公平。这张表说明了这点：差别B有十六分之八的机会变成差别2。<bookmark mark='c'/>现在把可能性大的连起来，穿过三轮，把机会相乘。<bookmark mark='d'/>得到一千零二十四分之二十七。很小。但五千对里，大约有一百三十对会沿着这条踪迹走到最后一轮。",
    # ------------------------------------------------------------------ the opening
    "So how does a careful site let you in?":
        "那么谨慎的网站怎么放你进来？<bookmark mark='a'/>它只存你密码加上随机的“盐”之后的哈希，而且故意用一种很慢的哈希。你登录时，它做同样的计算，再比较。<bookmark mark='b'/>每个人的盐都不同，所以小偷得一个人一个人地猜。2012年，领英丢了六百五十万个没加盐的哈希，大多数都被破解了。<bookmark mark='c'/>为什么要慢？我们量过。用快的哈希，一个处理器核心大约一天就能试遍八个小写字母的密码。用慢的，猜一次要六分之一秒。你登录时根本察觉不到。小偷却要花一千多年。<bookmark mark='d'/>可是小偷会买显卡，一次能猜几千个。所以最好的那些，比如 Argon2，每猜一次还要占很多内存。",
    # ------------------------------------------------------------------ the opening
    "Here's one good use. Publish a hash, and you can't change your mind about what's behind it. In 1979 Ralph Merkle did that for a whole pile of things at once.":
        "这里有个好用处。公布一个哈希，你就没法再对它背后的内容反悔了。1979年，Ralph Merkle 一次就对一大堆东西做到了这一点。<bookmark mark='a'/>给每一项算哈希。再两两一起哈希，再来，直到顶上只剩一个。它把下面的一切都钉死了。<bookmark mark='b'/>现在，要证明某一项在这堆里，这里是修复溢出的那次提交，只要亮出另外三个哈希。对方只知道最顶上的那个。他们一路往上算，再比较。<bookmark mark='c'/>我们的对上了。改一个字母，就对不上。有一百万项时，也只要亮出二十个。<bookmark mark='d'/>这棵树你还会见到：git 用它追踪代码，文件系统用它守护你的硬盘，区块链也建在它上面。",
    # ------------------------------------------------------------------ the opening
    "After that the Americans held an open contest for a new design. The winner, in 2012, was Keccak, now called SHA-3, and it works like a sponge.":
        "之后，美国人公开征集新的设计。2012年的优胜者是 Keccak，现在叫 SHA-3，它的工作方式像一块海绵。<bookmark mark='a'/>它有一千六百位的存储，和一种固定的搅拌方式。<bookmark mark='b'/>存储的一部分朝外。在那里吸进一段文件，搅一搅。再吸一段，再搅。然后挤：读出那一部分，搅一搅，再读，想读多久就读多久。<bookmark mark='c'/>其余的部分一直藏着。它不碰文件，也从不出来。所以没人能从答案接着算，因为他们手里并不是全部。<bookmark mark='d'/>我们的版本和 Python 自带的在每次测试里都一致。只是慢得多。",
    # ------------------------------------------------------------------ the opening
    "How do you hash a file of any length?":
        "任意长的文件怎么哈希？<bookmark mark='a'/>Ralph Merkle 和 Ivan Damgård 在1989年给出了办法。取一个把两样东西压成一样的小函数。把文件一段一段喂给它，每次都带上上一个结果。小函数不怕碰撞，整条链就不怕。<bookmark mark='b'/>可这里有个陷阱。答案就是机器记住的全部东西。所以谁拿到答案，谁就能从那里接着算。<bookmark mark='c'/>假设服务器给请求签名的办法，是把一个秘密接上消息再哈希。我们看到一个请求和它的标签。秘密我们不知道。但可以加上：role 等于 admin，然后接着算。<bookmark mark='d'/>服务器接受了。2009年，这一招对 Flickr 管用，HMAC 要哈希两次就是因为它。",
    # ------------------------------------------------------------------ the opening
    "It has gone wrong, more than once.":
        "这事出过岔子，而且不止一次。<bookmark mark='a'/>MD5 在1992年问世。2004年，王小云和同事利用它的内部结构，找到了两个撞在一起的输入。今天一台笔记本几秒就行。<bookmark mark='b'/>2008年，研究人员用它造出了一个假的认证机构，能为任何网站作保。2012年，名叫 Flame 的间谍软件用它冒充微软的更新。<bookmark mark='c'/>SHA-1 在2017年倒下：两个不同的PDF，哈希却相同。到2020年，花大约四万五千美元，就能对任意两份文件这么做。<bookmark mark='d'/>对 SHA-256 和 SHA-3，还没人做到。可是每一次，淘汰旧的都花了好几年。所以搭系统时要留好余地，在不得不换之前就能换掉哈希。",
    # ------------------------------------------------------------------ the opening
    "A hash function turns any file into a short number. For SHA-256 that's two hundred and fifty-six bits.":
        "哈希函数把任何文件变成一个短短的数。SHA-256 给出二百五十六位。<bookmark mark='a'/>我们希望没人能找到两个数相同的文件。这样的文件一定有，因为文件比数多。只是必须没法找到。<bookmark mark='b'/>生日的办法总是管用：随机哈希，直到有两个撞上。大约需要可能结果总数的平方根那么多次。<bookmark mark='c'/>我们把 SHA-256 截短到十六位、二十位，一直到三十二位，然后去找。平均值正好落在预测上。<bookmark mark='d'/>所以用二百五十六位时，撞上一次要花2的128次方次。没人付得起。",
    # ------------------------------------------------------------------ the opening
    "You want both, a secret and a seal. Which goes first?":
        "秘密和封印，你两样都要。先做哪个？<bookmark mark='a'/>2000年，Mihir Bellare 和 Chanathip Namprempre 给出了答案。先加密，再把封印盖在外面。对方先检查封印，假的绝不打开。<bookmark mark='b'/>今天一个工具就把两件事都做了。用得最多的是 GCM。它用计数器加密，标签是一个多项式：加密后的各块是系数，在一个秘密的位置上求值。<bookmark mark='c'/>我们的结果和标准一致。<bookmark mark='d'/>可是同一个起始数用了两次，攻击者就得到一个关于那个秘密位置的方程，可能很快就能伪造了。<bookmark mark='e'/>2016年的一项调查发现，有一百八十四台网站服务器正是这么做的。<bookmark mark='f'/>ChaCha20 也有一个同类搭档，叫 Poly1305。",
    # ------------------------------------------------------------------ the opening
    "How do you make one? The first idea was to chain the blocks as before, and keep only the last.":
        "怎么做一个？最早的想法是像之前那样把各块串起来，只留最后一块。<bookmark mark='a'/>这就是标签。如果你的消息长度都一样，可以证明它和密码本身一样安全。<bookmark mark='b'/>可假设长度不一样，而攻击者见过两条短消息和它们的标签。<bookmark mark='c'/>他们把两条接起来，并把第一个标签混进第二条消息。走到一半，第一个标签自己抵消了，链条的结尾就和第二条消息时一模一样。所以标签他们早就知道了。<bookmark mark='d'/>我们的伪造通过了。把长度放在最前面就能防住。<bookmark mark='e'/>另一种办法是1996年的 HMAC：先把密钥和消息一起哈希，再把密钥和得到的结果哈希一次。无数的网络请求都靠它签名。",
    # ------------------------------------------------------------------ the opening
    "Here's what happens without the wax.":
        "没有封蜡，会发生这种事。<bookmark mark='a'/>这是一份付款指令，用计数器方式加密。攻击者读不懂它，但知道这种指令长什么样。<bookmark mark='b'/>在这里翻转一位，消息里恰好也翻转那一位。于是他们算出怎样把0010变成9910，然后翻转那几位。<bookmark mark='c'/>银行打开它，付给 Alice 九千九百一十美元，而不是十美元。根本不需要密钥。完美的一次性密码本也有同样的弱点。<bookmark mark='d'/>所以你需要数字封蜡：一个由消息和密钥算出来的标签。没有密钥，就算见过许多真标签，也没人能为新消息造出一个合格的。",
    # ------------------------------------------------------------------ the opening
    "We built such a server, and tried it.":
        "我们造了一台这样的服务器，试了试。<bookmark mark='a'/>这是三个块，用AES加密，攻击者从没见过密钥。能问的只有一句：补齐对吗？看消息从每一块的右边冒出来。<bookmark mark='b'/>PIN等于四九二一；转账已获银行批准。<bookmark mark='c'/>一共问了六千四百一十二次，用了两秒。猜密钥要试2的128次方次。AES根本没人碰过。<bookmark mark='d'/>错就错在，还没检查信是不是真的，就先把它拆开了。",
    # ------------------------------------------------------------------ the opening
    "Now your helpful friend, who says which postcard made no sense.":
        "现在说说你那位好心的朋友，他会告诉你哪张明信片看不懂。<bookmark mark='a'/>消息要填满整块，所以末尾要补齐。缺三个字节，就写三、三、三。<bookmark mark='b'/>服务器解密一块时，最后一步是和前一块混合。所以你对前一块做的任何改动，都会一位不差地出现在结果里。<bookmark mark='c'/>假设服务器接着检查补齐得对不对，而它的回答会告诉你什么时候不对。哪怕只是答得慢一点也行。<bookmark mark='d'/>那就改掉前一块的最后一个字节，发过去。<bookmark mark='e'/>只有当隐藏的字节变成一时，补齐才显得正确，而这就告诉了你它原来是什么。<bookmark mark='f'/>最多试二百五十六次。然后瞄准两个二，再是三个三，一路往左。<bookmark mark='g'/>Serge Vaudenay 在2002年描述了它。此后十多年里，它的各种变体一再攻破安全的网页连接。",
    # ------------------------------------------------------------------ the opening
    "AES does one small postcard, sixteen bytes. What about a long letter?":
        "AES一次只管一张小明信片，十六个字节。那长信怎么办？<bookmark mark='a'/>可以每张单独处理。可同样的字节出来总是一样，我们的标志说明了后果。进去八十五种不同的块，出来也是八十五种，位置都没变。<bookmark mark='b'/>1976年的办法：把每一块和前一块的密文混合，开头用随机的东西。现在每一块都不同了。<bookmark mark='c'/>或者加密一个计数器，一、二、三，再把结果混进消息。这样AES就成了数据流，各块可以按任意顺序做，也可以同时做。<bookmark mark='d'/>它有一条规矩。同一把密钥，计数器绝不能两次从同一处开始。否则，你就是把一次性密码本用了两次。",
    # ------------------------------------------------------------------ the opening
    "If two rounds mix everything, why do ten? Because mixed isn't the same as safe.":
        "两轮就搅匀了一切，为什么要做十轮？因为搅匀了不等于安全。<bookmark mark='a'/>对缩短版AES的最好攻击能到七轮，而且还需要多得离谱的数据和时间。最后三轮是安全余量。<bookmark mark='b'/>对完整版，最好的成绩是2011年的一次攻击。它大约比试遍所有密钥快四倍，而那依然不可能做到。<bookmark mark='c'/>设计者就是这样选的：以已知最好的攻击为准，再多加几轮。<bookmark mark='d'/>没人证明过AES是安全的。我们信它，是因为世界上最厉害的人试着攻破它二十五年，还没有成功。",
    # ------------------------------------------------------------------ the opening
    "How soon does AES stop saying nearly?":
        "AES要多久才不再说“差一点”？<bookmark mark='a'/>取两条只差一位的消息，用同一把密钥加密。每个亮起的格子都是不同的位。一开始只有一个。<bookmark mark='b'/>一轮之后，这一位搅乱了它所在的字节，搅匀又把它散到整列：四个字节，十七位。<bookmark mark='c'/>第二轮里，这四个字节滑进四个不同的列，每一列又被搅匀。现在十六个字节全受了影响。<bookmark mark='d'/>从此，大约一半的位不同，看不出任何规律。Horst Feistel 把它叫做雪崩。",
    # ------------------------------------------------------------------ the opening
    "Now do all ten rounds. <bookmark mark='a'/> Here's the grid after each one. After only two, every byte depends on every byte you started with. The last round leaves out the blending, which makes undoing it tidier. <bookmark mark='b'/> And at the end: sixty-nine, C four, E zero, D eight. The standard prints the same sixteen bytes. Ours matches its other example too, and it undoes what it did. <bookmark mark='c'/> This code is for learning. Please never use it for real. It's slow, and its timing gives the key away, as you'll see. <bookmark mark='d'/> Your computer doesn't need it anyway. Since 2010 most processors have had AES built in, one instruction for each round.":
        "现在把十轮都做完。<bookmark mark='a'/>这是每一轮之后的网格。只过两轮，每个字节就和你开始时的每个字节都有关。最后一轮省掉了搅匀，这样还原起来更整齐。<bookmark mark='b'/>最后是：69、C4、E0、D8。标准里印的是同样的十六个字节。我们的也符合它的另一个例子，而且能把自己做的还原。<bookmark mark='c'/>这段代码是用来学习的。请千万别真拿去用。它很慢，而且它的用时会泄露密钥，你后面会看到。<bookmark mark='d'/>反正你的电脑也不需要它。从2010年起，大多数处理器都内置了AES，一条指令做一轮。",
    # ------------------------------------------------------------------ the opening
    "AES kneads sixteen bytes at a time, in a four by four grid. This example comes from the standard itself. Each round has four steps.":
        "AES每次揉十六个字节，排成四乘四的网格。这个例子就出自标准本身。每一轮有四步。<bookmark mark='a'/>先是 SubBytes：把每个字节换成另一个。换法来自上一部里的字节域：取能抵消它的那个字节，再打乱各位。53变成CA，再变成ED。只有这一步不是简单的算术，正是它让你没法像解方程组那样解开密码。<bookmark mark='b'/>ShiftRows 把各行往旁边滑：一格、两格、三格。<bookmark mark='c'/>MixColumns 把每一列搅匀。它用的数学和光盘上的编码一样，所以一列里改一个字节，四个全变。<bookmark mark='d'/>最后，混进一段密钥。替换、滑动、搅匀，然后再来一轮。",
    # ------------------------------------------------------------------ the opening
    "A cipher has to be undone, and wild answers can't be. Horst Feistel, at IBM, found a way through.":
        "密码必须能还原，而乱七八糟的回答还原不了。IBM 的 Horst Feistel 找到了一条路。<bookmark mark='a'/>把块切成两半。把右半边送进随便什么函数，把结果混进左半边，再把两边对调。这总能还原，因为右半边还在，你可以把同样的乱码再算一遍，然后去掉。<bookmark mark='b'/>要做几次？两次不够。取两个右半边相同的输入，它们左半边的差别会原样透过来。我们的检验每次都能抓到。<bookmark mark='c'/>1988年，Michael Luby 和 Charles Rackoff 证明三轮就够；如果攻击者还能要求解密，就要四轮。三轮时，我们的检验从没响过。<bookmark mark='d'/>1977年的美国标准DES，就是十六轮这样的操作。",
    # ------------------------------------------------------------------ the opening
    "Now the password machine. Ask it anything, and it gives a wild answer, always the same one for the same question.":
        "现在来造那台密码机器。问它什么，它都给出一个乱七八糟的回答，同样的问题永远是同样的回答。<bookmark mark='a'/>规则是：就算问题由对方来挑，也没有哪个快速的人能把它和一台“现抛硬币作答并记住答案”的机器分开。<bookmark mark='b'/>1986年，Oded Goldreich、Shafi Goldwasser 和 Silvio Micali 用任意一台“拉长机”造出了它。拿一台把一把密钥变成两把的机器，一把左，一把右。从树顶开始。问题的每一位，0往左走，1往右走。<bookmark mark='c'/>用 SHA-256 来拉长，问题1、0、1把你带到这里，这片叶子就是回答。<bookmark mark='d'/>为什么安全？把最上面一层换成真正的随机，再换下一层，依此类推。其中任何一步都没人能察觉。到最后，一切都是随机的。",
    # ------------------------------------------------------------------ the opening
    "So what do we really use? One answer is ChaCha20, by Daniel Bernstein, from 2008.":
        "那我们真正在用什么？一个答案是 ChaCha20，Daniel Bernstein 在2008年设计的。<bookmark mark='a'/>从一张四乘四的数字网格开始：四个固定的，八个来自密钥，一个计数器，还有一个每条消息只用一次的数。<bookmark mark='b'/>它只有三个动作：加、旋转、异或。<bookmark mark='c'/>先对各列做，再对各条对角线做，一共二十轮。很快，每个数都和其他所有数有关。<bookmark mark='d'/>把起始网格再加回去，就得到六十四个字节，可以用来遮住你的消息。计数器往前一格，又是六十四个。<bookmark mark='e'/>我们的结果和标准一致，在 Python 里每秒大约七百KB。好的C代码要快几千倍。而且它不查表，所以用时不会泄露什么。<bookmark mark='f'/>它在网页连接里，在 WireGuard 和 SSH 里，Linux 的随机数也靠它生成。",
    # ------------------------------------------------------------------ the opening
    "Passing a few tests isn't enough.":
        "通过几个检验还不够。<bookmark mark='a'/>这台小机器只有十七位的存储。可它跑出十三万一千位才开始重复，而且1和0差不多一样多。看起来很随机。<bookmark mark='b'/>但每个新位都是旧位的固定混合。有一种方法叫 Berlekamp–Massey，能找出任何数据流背后最小的这类机器。它需要的位数是存储大小的两倍。<bookmark mark='c'/>所以给它三十四位。它就算出了接线，把接下来的两千位全部猜对，一个不错。当密码用，它毫无价值。<bookmark mark='d'/>早期的手机把三台这样的机器接在一起，让它们走得磕磕绊绊。那也被破了，最后在通话过程中就能破。",
    # ------------------------------------------------------------------ the opening
    "We want a short key that behaves like a long one.":
        "我们想要一把短密钥，表现得像长密钥一样。<bookmark mark='a'/>于是找一台机器G，把几个随机位拉长成许多位。<bookmark mark='b'/>要求是这样：给人看它的输出，或者看真正的抛硬币，没有哪个快速的检验能分清。<bookmark mark='c'/>然后把消息和G的输出混合。如果你能从结果里学到什么，你就有了一个能分辨G和真硬币的检验。所以这密码和这台机器一样安全。<bookmark mark='d'/>1982年，Andrew Yao 发现，通过所有检验其实归结为一件事：没人能猜中下一位。<bookmark mark='e'/>到1999年，人们已经知道，只要有任何做起来容易、倒回去难的东西，就能造出这样的机器。",
    # ------------------------------------------------------------------ the opening
    "How do you prove that a scheme wins? Nobody can do it directly. So we make a bargain.":
        "怎么证明一个方案能赢？没人能直接做到。于是我们做个交易。<bookmark mark='a'/>假设有人，就叫A，能攻破这个方案。那就造出第二个攻击者B，专攻其中一个小零件，并把A当工具用。<bookmark mark='b'/>A成功了，B也会有差不多的成功机会。<bookmark mark='c'/>所以，只要那个小零件守得住，整个方案就守得住。<bookmark mark='d'/>为什么不把小零件也证明了？因为那就等于解决了P与NP的问题。<bookmark mark='e'/>所以这是一座塔。大方案立在小零件上，小零件立在几个困难问题上，而这些问题几十年来人人都在进攻。来造这些小零件吧。",
    # ------------------------------------------------------------------ the opening
    "Here's that offer to lock-pickers, as a game. Shafi Goldwasser and Silvio Micali wrote it down in 1982.":
        "这就是给开锁人的那个条件，写成一个游戏。Shafi Goldwasser 和 Silvio Micali 在1982年把它写了下来。<bookmark mark='a'/>一方拿着密钥。攻击者可以请它加密任何东西，次数不限。<bookmark mark='b'/>然后攻击者交出两条消息。对方抛硬币，加密其中一条。<bookmark mark='c'/>再问一些问题之后，攻击者要说出是哪一条。<bookmark mark='d'/>如果没有哪个快速的攻击者能明显胜过抛硬币，方案就是安全的。连你自己选的两条消息都分不清，就说明你没学到任何有用的东西。这项工作帮他们赢得了图灵奖。<bookmark mark='e'/>有一点立刻就能看出来。如果同一条消息每次看起来都一样，攻击者事先要来两份，一比就知道。所以每次都得加点新东西：新的随机数，或者一个绝不重复使用的数。不同的方案有不同的规矩，而事情出错，往往就是坏了这些规矩。",
    # ------------------------------------------------------------------ the opening
    "Shannon leaves no way round: a short key always tells an attacker something, if they have for ever. So let's say they don't.":
        "香农没留下别的路：只要攻击者有无穷的时间，短密钥总会泄露点什么。那就假定他们没有。<bookmark mark='a'/>第一条规则来自 Auguste Kerckhoffs，1883年。假定敌人完全知道你的系统怎么运作。设计会被公布、泄露、偷走。只有密钥是秘密。<bookmark mark='b'/>第二，攻击者是一个快速的算法。它可以抛硬币，但不能永远跑下去。<bookmark mark='c'/>第三，它可以比瞎猜好，但只能好一丝丝，小到可以忽略。<bookmark mark='d'/>换成数字是什么意思？1998年，一台专用机器用五十六个小时试遍了旧密码DES的所有密钥。全世界的比特币矿机，一年大约做2的94次方次运算。试遍AES的密钥，还要再多一百七十亿倍。",
    # ------------------------------------------------------------------ the opening
    "And you really can use it only once.":
        "而且真的只能用一次。<bookmark mark='a'/>用同一把密钥藏两条消息，再把两个结果混在一起。密钥抵消了，剩下的是一条消息和另一条的混合。<bookmark mark='b'/>这还读不出来。但猜一个常见的词，比如两边带空格的THE，沿着它滑动。猜对的地方，就能读出另一条消息。<bookmark mark='c'/>有三处读出了英语：code、under 和 bridge。每找到一处，两条消息都多露出一点，下一次就更好猜。<bookmark mark='d'/>这真的发生过。1942年，一家苏联工厂赶工，把一些密钥页印了两遍。美国的破译人员发现了。几十年里，在名叫 VENONA 的项目中，他们读出了大约三千条消息的部分内容，揪出了窃取原子弹机密的间谍。<bookmark mark='e'/>所以密钥必须随机、保密，而且只用一次。哪一条失守，就全完了。",
    # ------------------------------------------------------------------ the opening
    "Then Shannon worked out the price, in three lines.":
        "接着香农算出了代价，三行就够。<bookmark mark='a'/>拿一段密文，用每一把可能的密钥去解。每把密钥最多给出一条消息。<bookmark mark='b'/>如果密钥比消息少，总有某条消息从不出现。所以不可能是它。<bookmark mark='c'/>可就在刚才，它还是可能的。你知道了一点东西，秘密就不完美了。<bookmark mark='d'/>所以密钥至少要和消息一样多。也就是说，密钥要和你这辈子要发的所有东西一样长。<bookmark mark='e'/>而且你得把这把密钥秘密地交给朋友。要是办得到，干吗不直接用那个办法送消息呢？",
    # ------------------------------------------------------------------ the opening
    "Here's that guessing game, done with bits.":
        "还是那个猜数游戏，只是换成了位。<bookmark mark='a'/>1917年，AT&T 的 Gilbert Vernam 把消息的每一位和随机纸带上的一位混合。零就不变，一就翻转。这是HI，十六位，然后是密钥，以及要发出去的东西。密钥用一次，就再也不用。<bookmark mark='b'/>1949年，香农准确说出了什么叫完美保密：看到密文之后，你对消息的了解并不比之前多。<bookmark mark='c'/>而它做到了。看两位的表格。每一行是一条消息，每种可能的密文都恰好出现一次。所以不管你看到什么，它都可能来自任何一条消息，机会一样大。<bookmark mark='d'/>它不是难破，而是不可能破。再多时间也没用，量子计算机也没用。",
    # ------------------------------------------------------------------ the opening
    "In 1939, weeks before the war, the Poles gave everything they had to the British and the French.":
        "1939年，开战前几周，波兰人把手里的一切都交给了英国人和法国人。<bookmark mark='a'/>在布莱切利园，人们用“对照词”：消息里很可能出现的词。气象站每天发一份报告，格式总是一样。<bookmark mark='b'/>那个让人得意的特点，这下派上了用场。把猜的词沿着消息滑动。只要有字母碰上自己，这个词就不可能在那里。<bookmark mark='c'/>在我们的消息里，十五个位置一下子排除了九个。<bookmark mark='d'/>Alan Turing 和 Gordon Welchman 设计了一台叫 Bombe 的机器。它拿一个对照词，跑遍转子设置，把自相矛盾的统统扔掉。<bookmark mark='e'/>到战争结束时，这种机器有两百多台。另一种机器 Colossus 是电子的、可编程的，它在破译另一种德国密码。",
    # ------------------------------------------------------------------ the opening
    "The first break came from a young Polish mathematician, Marian Rejewski, in 1932.":
        "第一次突破来自一位年轻的波兰数学家，Marian Rejewski，1932年。<bookmark mark='a'/>操作员为每条消息选三个字母，为保险起见打两遍。所以第一个和第四个字母藏的是同一样东西。有了一天的消息，Rejewski 就能知道这两步合起来把字母表的每个字母送到哪里。<bookmark mark='b'/>跟着箭头走：A到I，I到D，最后又回到起点。这里有两个长度为十三的圈。现在插上十根线。圈里的字母全变了，圈的长度却没变。<bookmark mark='c'/>这背后有一条定理。接线板在进去时作用一次，出来时又作用一次，所以它只不过给字母改了名字。<bookmark mark='d'/>所以圈的长度只取决于转子，别的转子设置给出别的长度。<bookmark mark='e'/>波兰人把大约十万种设置编成目录，每天查表就行。接线的那一百五十万亿种方式，完全不起作用了。",
    # ------------------------------------------------------------------ the opening
    "Arthur Scherbius patented this machine in 1918, and every branch of the German military came to use it.":
        "1918年，Arthur Scherbius 为这台机器申请了专利，后来德军各个军种都用上了它。<bookmark mark='a'/>按下一个键，电流穿过接线板和三个转子。每个转子都是二十六根乱接的线。<bookmark mark='b'/>到头后，反射器让它从另一条路返回，点亮一盏灯。每个字母之前，右边的转子转一格，其他的偶尔也转。<bookmark mark='c'/>我们的版本通过了标准测试，这里它藏的是一份天气报告。把结果再送进去一遍，消息就回来了。现在顺着每一列往下看，绝对找不到相同的两个字母。<bookmark mark='d'/>接线板有十根线，摆法有一百五十万亿种。<bookmark mark='e'/>再算上转子，每天的设置是一亿五千九百万万亿种里的一种。",
    # ------------------------------------------------------------------ the opening
    "So how many friends are there? William Friedman found a lovely test in 1922.":
        "那么有几个朋友？William Friedman 在1922年找到一个漂亮的检验。<bookmark mark='a'/>从文字里随机取两个字母，它们相同的机会有多大？英语里有很多E和T，所以大约是百分之六点五。如果所有字母一样常见，就不到四。<bookmark mark='b'/>我们的整篇密文是四点五，接近随机。<bookmark mark='c'/>现在猜一个长度。比如七：每隔七个取一个字母。猜对了，这些字母就都出自同一个朋友，这个机会就会跳回英语的水平。<bookmark mark='d'/>我们从一试到二十。七很突出，它的两倍十四也是。密钥词有七个字母。",
    # ------------------------------------------------------------------ the opening
    "The seven friends are a keyword.":
        "那七个朋友，其实就是一个密钥词。<bookmark mark='a'/>Giovan Battista Bellaso 在1553年描述了它，不过功劳后来记在了 Blaise de Vigenère 名下。每个字母按密钥词的下一个字母移位，这里是 BABBAGE，反复循环。A移零位，B移一位，G移六位。<bookmark mark='b'/>这五个E变成了K、E、F、E和K。计数被抹平，肯迪的方法就没处下手了。<bookmark mark='c'/>人们叫它“无法破译的密码”，信了它三百年。<bookmark mark='d'/>后来，Charles Babbage 在1854年，Friedrich Kasiski 在1863年，看出了弱点。只要弄清密钥词有多长，剩下的就是几个简单的移位。",
    # ------------------------------------------------------------------ the opening
    "Next we need to tell a good guess from a bad one.":
        "接下来要能分辨猜测的好坏。<bookmark mark='a'/>我们翻遍其他小说的六百万个字母，数出每一段连续四个字母。猜测里常见的片段多，得分就高；乱码得分就低。<bookmark mark='b'/>现在往上爬。交换密钥里的两个字母，得分提高就保留。看它慢慢变清楚：先是短词，再是长词，然后是：Call me Ishmael。Some years ago, never mind how long precisely。<bookmark mark='c'/>你可能卡在一座并非最高的小山上。我们第一次就是。于是把密钥打乱重来，另外五次都到了同一个更高的分数。<bookmark mark='d'/>六百个字母，全部正确，只用几秒钟。爱伦·坡在1843年就明白：只要有人肯数，这种密码什么也藏不住。",
    # ------------------------------------------------------------------ the opening
    "The teacher's trick is more than a thousand years old. Al-Kindi, a philosopher in Baghdad, wrote it down in the ninth century.":
        "老师这一招有一千多年历史了。九世纪，巴格达的哲学家肯迪把它写了下来。<bookmark mark='a'/>数一数每个字母在密文里出现多少次，再对普通文字做同样的事。替换会把柱子挪来挪去，却改变不了它们的高度。<bookmark mark='b'/>这里最常见的字母是W，将近百分之十三。英语里是E，也将近百分之十三。所以W多半就是E。<bookmark mark='c'/>把所有字母都这样配对，就有了第一个猜测。<bookmark mark='d'/>它大部分是错的，因为六百个字母还不足以把少见的字母排准。但这是个开头。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ Hook
    "This is our logo:":
        "这是我们的标志：一百二十八乘九十六个灰色像素，每个一字节。<bookmark mark='a'/>现在用 AES 加密它，这是保护着世界上大部分通信的密码，"
        "密钥 128 位。这是密文，画成像素。你仍然能看出这个标志。<bookmark mark='b'/>AES 本身没有任何问题。图像被切成七百六十八个十六字节的块，"
        "每一块都单独加密，用的是最直接的办法。相同的背景块给出相同的密文块：只出现了八十五种不同的块，和原图里一样多。<bookmark mark='c'/>同一个"
        "密码、同一把密钥，换成把每一块和前一块链起来的模式，得到的是这个：每一块都不同。<bookmark mark='d'/>为了看清差别，给每个十六字节的密文块"
        "涂上一种颜色，颜色就取它自己的前三个字节。在 ECB 下，标志一目了然；链起来以后，只剩五彩纸屑。<bookmark mark='e'/>密码只是一个部件。"
        "保密来自它的用法，以及证明这样用是安全的。这就是这一部分。",
    "For two thousand years secret writing was a contest":
        "两千年来，秘密书写是造密码的人和破密码的人之间的较量，而破译者通常赢。<bookmark mark='a'/>Caesar 平移字母。九世纪，al-Kindi 说明了"
        "怎样靠数字母来破解任何这类密码。用许多种平移的密码撑了三百年，Enigma 机撑了十年，直到波兰和英国的数学家攻破它，靠的还是计数。<bookmark "
        "mark='b'/>然后在1949年，Claude Shannon 证明了完美保密的代价：一把和消息本身一样长的密钥。<bookmark mark='c'/>现代密码学用一个假设绕开了"
        "他的定理：攻击者的计算能力是有限的。从数据加密标准到 AES，一切都建在这个假设上，然后再用尽全力攻击自己的构造。",
    "Part 29 of Computer Science, Built: Secrets.":
        "计算机科学，从零搭建，第29部分：秘密。<bookmark mark='a'/>这一部分包括：古典密码以及它们如何陷落，止于 Enigma；Shannon 的完美保密，以及"
        "密钥很短时安全能意味着什么；伪随机生成器、伪随机函数与伪随机置换，其余一切都由它们搭成；从零写出 AES，建在第28部分的字节域上；让它能"
        "安全使用的工作模式、消息认证码和哈希函数；还有各种攻击：差分密码分析、计时，以及糟糕的随机数。",
    # ------------------------------------------------------------------ Substitution
    "Chapter one. Substitution, and frequency analysis.": "第1章。替换密码与频率分析。",
    "The oldest ciphers replace each letter by another.":
        "最古老的密码把每个字母换成另一个。<bookmark mark='a'/>Caesar 把每个字母沿字母表平移三位。平移一共只有二十六种，所以只要怀疑是平移，谁都"
        "可以把它们全试一遍。<bookmark mark='b'/>替换密码允许用字母表的任意一种重排作为密钥。这是一把，以及《白鲸》开头在它之下的样子。<bookmark "
        "mark='c'/>密钥有二十六的阶乘个，大约四乘十的二十六次方。每秒试十亿个，要试一百三十亿年，差不多是宇宙的年龄。<bookmark mark='d'/>巨大的"
        "密钥空间是必要的，但并不够。这个密码几秒钟就会被攻破。",
    "The method was written down in Baghdad":
        "这个方法是九世纪时由哲学家 al-Kindi 在巴格达写下的，收在一部关于破译密信的手稿里。<bookmark mark='a'/>数一数密文里每个字母出现的次数，"
        "再和这门语言里字母出现的频率比较。替换会把柱子挪来挪去，却改变不了它们的高度。<bookmark mark='b'/>这里密文中最常见的字母是 W，占将近"
        "百分之十三；英语中最常见的字母是 E，也占将近百分之十三。W 多半就是 E。<bookmark mark='c'/>按名次把每个字母配起来，就得到密钥的第一个猜测。"
        "<bookmark mark='d'/>它大部分位置都是错的，因为六百个字母不足以可靠地给较少见的字母排名。但这是一个起点，剩下的就是搜索。",
    "To search, we need a way to score a guess.":
        "要搜索，我们需要给猜测打分的办法。<bookmark mark='a'/>我们在其他小说的六百万个字母里数出每一段四个字母的连写，再按候选文本中这些连写出现的"
        "可能性给它打分。英语得分高，乱码得分低。<bookmark mark='b'/>然后爬山：交换密钥中的两个字母，如果分数提高就保留这次交换。看文本逐渐清晰。"
        "先冒出常见的短词，再是长一些的，然后：叫我以实玛利吧。几年前，别管具体多久。<bookmark mark='c'/>爬山可能困在一个假的山峰上，我们的第一次"
        "尝试就是这样，所以我们从稍加扰动的起始密钥重来几次；另外五次都到达了同一个更高的分数。<bookmark mark='d'/>六百个字母，个个正确，Python "
        "只用了几秒。Edgar Allan Poe 在1843年就知道：对一个肯花功夫计数的人，替换密码什么也藏不住。",
    # ------------------------------------------------------------------ Vigenere
    "Chapter two. Vigenère, and the index of coincidence.": "第2章。维吉尼亚密码与重合指数。",
    "The defence against counting is to use many substitutions.":
        "对付计数的办法是使用许多种替换。<bookmark mark='a'/>Giovan Battista Bellaso 在1553年描述了它，后来它被归到 Blaise de Vigenère 名下：用"
        "一个关键词的下一个字母来平移每个字母，这里是 BABBAGE，循环使用。A 平移零位，B 平移一位，G 平移六位。<bookmark mark='b'/>现在同一个明文字母"
        "会变成不同的密文字母。这五个 E 分别被加密成 K、E、F、E 和 K。字母计数被抹平了，al-Kindi 的方法无从下手。<bookmark mark='c'/>它被称为"
        "不可破译的密码，被信任了三百年。<bookmark mark='d'/>然后，Charles Babbage 在1854年、Friedrich Kasiski 在1863年看出了弱点：一旦知道关键词"
        "的长度，这个密码就散成一个个简单的平移。",
    "William Friedman gave the test its modern form in 1922.":
        "William Friedman 在1922年给了这个检验现代的形式。<bookmark mark='a'/>重合指数是从一段文本里随机挑两个字母、它们相同的概率。英语很不均匀，"
        "E 和 T 很多，所以得分约百分之六点五；字母均匀分布时得分是二十六分之一，不到百分之四。<bookmark mark='b'/>我们整段密文得分百分之四点五："
        "接近随机，正如密码所期望的。<bookmark mark='c'/>现在猜一个密钥长度，把密文分成那么多列：每组的第一个字母、第二个字母，依此类推。如果猜对了，"
        "每一列只被一个字母平移过，它的指数就跳回英语的水平。<bookmark mark='d'/>把一到二十的每个长度都试一遍。七格外突出，还有十四，它的两倍。"
        "密钥有七个字母。",
    "With the length known, each column is a Caesar cipher.":
        "知道了长度，每一列就是一个凯撒密码。<bookmark mark='a'/>对第一列，试遍二十六种平移，衡量每个结果的字母计数离英语有多远。有一种平移，B，"
        "比其他任何一种都吻合得多。<bookmark mark='b'/>对七列中的每一列重复，关键词就自己显现出来：BABBAGE。全部六百个字母都解密了。<bookmark "
        "mark='c'/>这个教训比这个密码活得更久。一把短密钥反复使用，会在密文里留下规律，而统计会找到它们。这一部分里的每个密码，要么像 Shannon 的那样"
        "只用一次密钥，要么把它拉伸成永不重复的东西。",
    # ------------------------------------------------------------------ Enigma
    "Chapter three. Enigma.": "第3章。Enigma。",
    "Enigma, patented by Arthur Scherbius in 1918":
        "Enigma 由 Arthur Scherbius 在1918年申请专利，德国军队的每个军种都在用，它把维吉尼亚的想法机械化了。<bookmark mark='a'/>按下一个键，电流"
        "先经过接线板，再穿过三个转子，每个转子都是二十六个字母的一种固定接线：一个置换。<bookmark mark='b'/>反射器把电流送回去，再穿过转子和接线板，"
        "点亮一盏灯。每个字母之前，右边的转子转一格，其他转子时不时也转，所以每个字母都由不同的置换加密。<bookmark mark='c'/>我们的模拟通过了标准"
        "测试，并加密了一份天气报告。反射器带来两个后果：把密文再加密一次就还原出消息，而且没有字母会被加密成它自己。顺着每一列看：从来不是同一个"
        "字母。<bookmark mark='d'/>接线板的十根线有一百五十万亿种接法。<bookmark mark='e'/>再加上从五个转子中选三个及其顺序、以及它们的起始位置，"
        "操作员每天要从一亿五千九百亿亿把密钥中选一把。",
    "The first break came from mathematics.":
        "第一次突破来自数学。年轻的波兰数学家 Marian Rejewski 在1932年开始研究 Enigma。<bookmark mark='a'/>操作员在每条消息开头放一个三个字母的消息"
        "密钥，为了保险加密两遍。所以第一个和第四个字母是同一个字母在两个不同置换下的结果；从一天的消息里，Rejewski 能重建这两个置换的乘积：字母表"
        "的一个置换。<bookmark mark='b'/>这是我们模拟的转子在某个设置下的这个乘积，写成循环：A 到 I，I 到 D，依此类推，两个长度为十三的循环。现在接上"
        "十根接线板的线。循环里的字母完全变了；循环的长度没有变。<bookmark mark='c'/>这是群论里的一条定理：接线板 S 在进去和出来时各用一次，所以它"
        "对乘积做了共轭，而共轭只给字母改名，不改变循环的形状。<bookmark mark='d'/>所以循环长度，也就是这一天的特征，只取决于转子。换一个设置，形状"
        "就不同。<bookmark mark='e'/>波兰人造了一台设备，把每一种转子设置的特征编成目录，共十万种，然后靠查表找出每天的设置，完全无视接线板那一百五十"
        "万亿种可能。",
    "In 1939, weeks before the war,":
        "1939年，开战前几个星期，波兰人把他们掌握的一切交给了英国和法国。在布莱切利园，工作从数学转向了机器。<bookmark mark='a'/>英国人依靠已知明文"
        "片段：一条消息很可能包含的词。气象站每天都按固定格式发送天气报告。<bookmark mark='b'/>要给片段定位，就把它沿着密文滑动。只要片段中某个字母"
        "对上了同一个密文字母，那个位置就不可能，因为 Enigma 从不把字母加密成它自己。<bookmark mark='c'/>在我们的消息上，十五个位置中有九个立刻被"
        "排除。<bookmark mark='d'/>Turing 和 Welchman 设计了 Bombe：一台电气机器，拿一个已定位的片段去试遍转子设置，凡是导致矛盾的设置都排除。"
        "<bookmark mark='e'/>到战争结束时，两百多台 Bombe 在运转，而 Colossus，第一批可编程的电子计算机，正在破译另一种德国密码：Lorenz 电传密码。"
        "反射器优雅的对称性，正是这台机器的弱点。",
    # ------------------------------------------------------------------ Perfect
    "Chapter four. Perfect secrecy.": "第4章。完美保密。",
    "Is there a cipher no amount of cleverness can break?":
        "有没有一种密码，再聪明也破不了？<bookmark mark='a'/>1917年，AT&T 的 Gilbert Vernam 把电传消息的每一位与随机密钥纸带上的一位结合起来：异或。"
        "这是 HI，十六位，一把密钥，以及密文。密钥只用一次，永不再用。<bookmark mark='b'/>1949年，Shannon 把保密说得精确了。如果看到密文不改变任何"
        "消息的概率，这个密码就是完美保密的：攻击者事后相信的，就是他们事先相信的。<bookmark mark='c'/>一次一密满足它。以两位为例，看这张表：每一行，"
        "也就是一条消息，恰好包含每个密文一次。所以任何密文都能由任何消息在恰好一把密钥下得到；密钥均匀时，不管消息是什么，每个密文都同样可能。"
        "<bookmark mark='d'/>不是难以破解，而是不可能。任何计算机、任何时间、任何量子机器都无济于事。",
    "Shannon also proved the catch,":
        "Shannon 也证明了其中的代价，证明只有三行。<bookmark mark='a'/>任取一个密文，在每一把可能的密钥下解密。每把密钥至多给出一条消息。<bookmark "
        "mark='b'/>如果密钥比消息少，这张列表里就缺某条消息：给定这个密文，它的概率是零。<bookmark mark='c'/>可是密文到达之前，它是可能的。看到密文"
        "改变了攻击者的信念，所以这个密码不是完美保密的。<bookmark mark='d'/>完美保密需要至少和消息一样多的密钥，也就是一把和你将要发送的一切一样长"
        "的密钥。<bookmark mark='e'/>而这把密钥必须秘密地送到另一方。如果你有安全的办法送出这么长的密钥，你本可以直接把消息送过去。",
    "And the pad must be used once.":
        "而且一次一密只能用一次。<bookmark mark='a'/>用同一把密钥加密两条消息，窃听者把两个密文异或，就得到两条消息的异或：密钥抵消了。<bookmark "
        "mark='b'/>那还不是任何一条消息，但英语是有冗余的。在一条消息的某个位置猜一个常见词，空格 T H E 空格；把它异或进去，就能读出另一条消息在那里"
        "说了什么。沿着滑动。<bookmark mark='c'/>在三个偏移处，结果是英语：code、under 和 bridge。每一次命中都揭开两条消息各一小段，每一段又提示下一个"
        "猜测。<bookmark mark='d'/>这真的发生过。1942年，一家苏联工厂在战时压力下把一些密码本页印了两份。美国 VENONA 项目的破译者注意到了，在此后几十年"
        "里读出了大约三千条消息的部分内容，揭露了原子间谍。<bookmark mark='e'/>一次一密的完美有三个条件，每一个都很脆弱：随机、保密、只用一次。",
    # ------------------------------------------------------------------ Definitions
    "Chapter five. What secure means.": "第5章。安全意味着什么。",
    "Shannon's theorem is final:":
        "Shannon 的定理是定论：密钥比消息短时，密文总会向拥有无限时间的攻击者泄露些什么。所以现代密码学限制攻击者。<bookmark mark='a'/>第一，"
        "Auguste Kerckhoffs 在1883年提出的一条规则：假定敌人知道你的系统如何工作。只有密钥是秘密，因为算法会泄露、会被公开、会被偷走。<bookmark "
        "mark='b'/>第二，攻击者是一个高效算法：它可以抛硬币，运行时间是密钥长度的多项式。<bookmark mark='c'/>第三，它比盲猜多出的优势必须是可忽略的："
        "小于任何多项式分之一，比如二的负 n 次方。<bookmark mark='d'/>具体数字：1998年，一台专用机器花了五十六个小时试遍 DES 的每一把密钥。全世界所有"
        "比特币矿工加起来，一年大约计算二的九十四次方个哈希。二的一百二十八次方是它的一百七十亿倍。这就是 AES 所留的余量。",
    "What should the attacker be unable to do?":
        "攻击者应该不能做到什么？Goldwasser 和 Micali 在1982年用一个游戏作答。<bookmark mark='a'/>挑战者持有秘密密钥，攻击者可请求任意消息的加密。<bookmark mark='b'/>随后攻击者给出两条等长消息，挑战者抛硬币选一条加密并返回。<bookmark mark='c'/>攻击者还能继续查询，最后猜加密的是哪一条。<bookmark mark='d'/>若任何高效攻击者都不能以显著超过二分之一的概率猜对，方案就是安全的。这与语义安全等价：除了长度等允许泄露的信息，攻击者学不到可利用的消息性质。<bookmark mark='e'/>对确定性的无状态加密，攻击者可预先查询第一条消息并比较密文。因此这个游戏要求新鲜随机性。另一种方案是有状态地管理唯一 nonce，并使用遵守 nonce 规则的安全定义。CBC 的 IV 要不可预测；CTR 在同一密钥下不能重复计数器块。",
    "How do you prove a scheme wins this game?":
        "怎样证明一个方案赢得这个游戏？不能直接证：没人知道怎么做。而是靠归约，第26部分的方法。<bookmark mark='a'/>假设某个敌手 A 攻破了这个方案。"
        "构造一个新算法 B 去攻击一个更简单的原语，比如伪随机生成器：B 在内部运行 A，用它拿到的原语为 A 模拟这个方案。<bookmark mark='b'/>如果 A 以某个"
        "优势获胜，B 获胜的优势也差不多。<bookmark mark='c'/>所以只要原语是安全的，方案就是安全的。<bookmark mark='d'/>为什么不连原语也证明安全？因为"
        "证明任何高效算法都对付不了它，就会把 P 与 NP 分开。<bookmark mark='e'/>所以密码学是一座塔：方案归约到原语，原语归约到少数几个难题，而这些难题"
        "被所有人攻击了几十年。接下来两章搭建这些原语。",
    # ------------------------------------------------------------------ Prg
    "Chapter six. Pseudorandom generators.": "第6章。伪随机生成器。",
    "Shannon needs a key as long as the message.":
        "Shannon 需要一把和消息一样长的密钥。伪随机生成器让一把短密钥看起来很长。<bookmark mark='a'/>它是一个高效函数 G，把 n 位的随机种子拉伸成"
        "更多的位。<bookmark mark='b'/>要求是：对一个给定的串，没有任何高效的检验能以超过可忽略的优势分辨它是来自随机种子下的 G，还是真正随机的。"
        "<bookmark mark='c'/>然后把消息与 G 作用在密钥上的输出异或。如果攻击者能从这个密文中学到关于消息的任何东西，我们就能把这个攻击者变成一个把 G "
        "的输出和随机区分开的检验。所以这个密码和生成器一样安全。<bookmark mark='d'/>姚期智在1982年证明，通过所有检验等价于一个简单的性质：没有人能"
        "根据前面的位预测下一位。<bookmark mark='e'/>到1999年，人们已经能从任何单向函数造出伪随机生成器：任何容易计算、难以求逆的函数都行。",
    "Passing statistical tests is not enough;":
        "通过统计检验是不够的；定义说的是每一个高效检验。<bookmark mark='a'/>这是第5部分的线性反馈移位寄存器：十七位，反馈多项式选得让周期达到最大，"
        "十三万一千多位。它的输出很均衡，看起来是随机的。<bookmark mark='b'/>但每一位都是前面若干位的固定异或。第28部分的 Berlekamp-Massey 算法，"
        "在二元域上运行，能从任何序列两倍长度的位里找出产生它的最短寄存器。<bookmark mark='c'/>给它这三十四位，它就返回反馈多项式，从此每一个后续的位"
        "都能算出：两千位全部预测正确，没有错误。作为密钥流，这毫无用处。<bookmark mark='d'/>真正的设计会加入非线性。GSM 手机把三个寄存器以不规则的"
        "时钟组合起来，那也被攻破了，最后借助预先计算的表做到了实时破解。",
    "What is used in practice?":
        "实践中用的是什么？Daniel Bernstein 在2008年提出的 ChaCha20。<bookmark mark='a'/>它的状态是一个四乘四的三十二位字网格：四个常数、八个字的"
        "密钥、一个块计数器，以及一个随机数，也就是每条消息只用一次的数。<bookmark mark='b'/>整个密码就是一个小函数，四分之一轮，只用三种运算：加、"
        "循环移位、异或。<bookmark mark='c'/>二十轮先把它作用在每一列上，再作用在每条对角线上，于是每个字很快就依赖于其他所有字。<bookmark mark='d'/>"
        "再把起始网格加回去，就得到六十四字节的密钥流；计数器加一，得到下一个六十四字节。<bookmark mark='e'/>我们的实现与标准的测试向量一致。在 "
        "Python 里大约每秒七百千字节；向量化的 C 每秒几个吉字节。没有查找表，也没有依赖秘密的分支，它不会通过时间泄露任何东西。<bookmark mark='f'/>"
        "它加密 TLS 1.3、WireGuard 和 SSH 连接，也为 Linux 生成随机数。",
    # ------------------------------------------------------------------ Prf
    "Chapter seven. Pseudorandom functions and permutations.": "第7章。伪随机函数与伪随机置换。",
    "A generator gives one long random-looking string.":
        "生成器给出一个看起来随机的长串。我们常常需要更多：一个函数，对我们问的任何输入都给出看起来随机的答案，而且每次都一样。<bookmark mark='a'/>"
        "伪随机函数是一个带密钥的函数，即使由攻击者来选输入，也没有高效的攻击者能把它和真正随机的函数区分开。<bookmark mark='b'/>Goldreich、"
        "Goldwasser 和 Micali 在1986年用任意生成器造出了一个。取一个把输入长度加倍的生成器，把输出分成左半和右半。从根上的密钥出发，沿着一棵树往下走，"
        "按输入的各位走：零表示取左半，一表示取右半。<bookmark mark='c'/>用 SHA-256 作生成器，输入一、零、一走到这里，这片叶子就是输出。<bookmark "
        "mark='d'/>证明是一个混合论证。把最上面一层换成真正的随机；再换下一层；依此类推，一次一层。如果任何一步能被察觉，那就攻破了生成器。n 步之后，"
        "这个函数就是真正随机的。",
    "A block cipher must be a permutation:":
        "分组密码必须是一个置换：每个密文必须解密成唯一的明文。而看起来随机的函数不一定可逆。IBM 的 Horst Feistel 找到了桥梁。<bookmark mark='a'/>"
        "把分组分成两半。右半经过任意一个函数 f，结果异或进左半，然后两半交换。不管 f 是什么，这一轮都能撤销：你知道 R，就能再算一次 f(R)，把它异或"
        "掉。<bookmark mark='b'/>要几轮才能看起来随机？两轮不够。输入两个右半相同的数：输出的左半之差总是恰好等于输入之差。我们的检验每次都能抓住"
        "一轮和两轮。<bookmark mark='c'/>Luby 和 Rackoff 在1988年证明，用伪随机轮函数的三轮给出伪随机置换，四轮给出一个即使攻击者还能要求解密也依然"
        "安全的置换。在三轮上，我们的检验从未触发。<bookmark mark='d'/>1977年的数据加密标准就是十六轮 Feistel。",
    "Is a pseudorandom permutation also a pseudorandom function?":
        "伪随机置换也是伪随机函数吗？几乎是，而差别很重要。<bookmark mark='a'/>置换从不两次给出同一个输出。随机函数会，按第17部分的生日悖论，大约在"
        "可能输出个数的平方根之后。<bookmark mark='b'/>在那之前两者看起来一样：对 q 次查询，区分它们的优势至多是 q 的平方除以二的 n 加一次方。<bookmark "
        "mark='c'/>对六十四位的分组，比如三重 DES 或 Blowfish，平方根是二的三十二次方个分组：只有三十二吉字节。<bookmark mark='d'/>2016年的 Sweet32 "
        "攻击正是利用了这一点。在使用六十四位密码、长期保持的 HTTPS 连接中，碰撞的密文块泄露了两个明文块的异或，最终泄露了一个秘密 cookie。<bookmark "
        "mark='e'/>这就是 AES 采用一百二十八位分组的原因，也是协议远在生日界之前就更换密钥的原因。",
    # ------------------------------------------------------------------ Aes
    "Chapter eight. The Advanced Encryption Standard.": "第8章。高级加密标准。",
    "DES, the Data Encryption Standard,":
        "DES，数据加密标准，由 IBM 设计，1977年发布，密钥五十六位，批评者从一开始就说它太短。<bookmark mark='a'/>1998年，电子前哨基金会用定制芯片造了"
        "一台叫 Deep Crack 的机器，花了二十五万美元，它在五十六小时内找到了一把 DES 密钥。<bookmark mark='b'/>替代者是公开选出的。从1997年起，美国标准"
        "机构举办了一场竞赛：来自世界各地的十五个设计，三年的公开攻击。获胜的是两位比利时密码学家 Daemen 和 Rijmen 的 Rijndael，2001年以 AES 之名发布。"
        "<bookmark mark='c'/>它不是 Feistel 网络，而是代换–置换网络：一层非线性代换，一层线性混合，一把轮密钥，对一百二十八位密钥重复十次。二十五年"
        "过去了，人们知道的攻击并不比试遍所有密钥好多少。",
    "AES works on a four by four grid of bytes,":
        "AES 作用在一个四乘四的字节网格上，叫作状态，按列填充。这是标准里的例子，已经异或进了密钥。一轮有四步。<bookmark mark='a'/>SubBytes 把每个字节"
        "换成它的 S 盒值。S 盒就是第28部分的字节域：取这个字节在域中的逆，再施加一个固定的仿射变换。五十三的逆是 C A，输出是 E D。求逆让 AES 成为"
        "非线性的；选它，是因为它是字节上的函数所能达到的离线性最远的。<bookmark mark='b'/>ShiftRows 把第一行循环移一位，第二行移两位，第三行移三位。"
        "<bookmark mark='c'/>MixColumns 把每一列乘以同一个域上的一个固定矩阵。这个矩阵是最大距离可分的，正是 Reed-Solomon 码的性质：改变一列中的一个"
        "字节，输出的四个字节全都改变。<bookmark mark='d'/>最后异或轮密钥，它由密码密钥经一个小小的密钥编排得到。代换负责混淆；移位和混合负责扩散。",
    "Now run all ten rounds.":
        "现在把十轮全部跑完。<bookmark mark='a'/>这是每一轮之后的状态。两轮之内，每个字节都依赖于输入和密钥的每个字节。最后一轮省掉 MixColumns，这让解密，"
        "也就是逆序执行的逆步骤，和加密形状相同。<bookmark mark='b'/>第十轮之后：六九、C 四、E 零、D 八。标准的附录给出同样的十六个字节。我们的 AES "
        "也与标准的第二个例子一致，并且能解密自己加密的东西。<bookmark mark='c'/>这是用来学习的代码。永远不要把它或任何类似的东西用于真实场合：它很慢，"
        "而且正如第十五章所示，它的查表会通过时间泄露密钥。<bookmark mark='d'/>自2010年以来，大多数处理器都有 AES 指令，一条指令一轮，大约每个时钟周期"
        "一个字节。",
    # ------------------------------------------------------------------ Avalanche
    "Chapter nine. The avalanche.": "第9章。雪崩。",
    "How quickly does AES forget where a change came from?":
        "AES 多快会忘掉一个改动来自哪里？<bookmark mark='a'/>在同一把密钥下加密两个只差一位的明文，每一轮之后点亮状态中不同的位。开始时，一位。"
        "<bookmark mark='b'/>第一轮之后，S 盒把这一位变成了它所在字节的好几位，MixColumns 又把它们扩散到整列：四个字节，十七位。<bookmark mark='c'/>"
        "第二轮，ShiftRows 把这四个字节送到四个不同的列，MixColumns 再把每个扩散开：全部十六个字节。<bookmark mark='d'/>此后，大约一半的位不同，而且看不"
        "出任何规律。Horst Feistel 称之为雪崩：输入的一个小改动应当彻底改变输出。",
    "One example could be luck,":
        "一个例子可能是运气，所以我们把随机明文的一个随机位翻转了四百次。<bookmark mark='a'/>平均而言，开始时一位不同，第一轮后十六位，从第二轮起六十四"
        "位：一百二十八位的一半。<bookmark mark='b'/>十轮全部结束后，这是每次试验中不同的位数。随机置换会给出二项分布，以六十四为中心，标准差五点六六。"
        "我们测得六十三点六和五点四五：四百个样本所能显示的最随机的程度。<bookmark mark='c'/>Tavares 和 Webster 称之为严格雪崩准则：只要任意一个输入位"
        "翻转，每个输出位都应以二分之一的概率翻转。",
    "If two rounds already diffuse everything, why ten?":
        "既然两轮已经把一切都扩散开了，为什么要十轮？因为扩散不等于安全。<bookmark mark='a'/>对轮数减少的 AES-128，最好的攻击用不可能差分和中间相遇的"
        "思路，能达到七轮，需要海量的数据和时间。最后三轮是余量。<bookmark mark='b'/>对完整的密码，已知最好的密钥恢复，2011年的双团攻击，需要二的一百"
        "二十六点一次方次运算：比试遍所有密钥快四倍，依然不可能。<bookmark mark='c'/>设计者按照他们所知的最好攻击，再加上余量，来确定轮数。更快的设计"
        "多半就是删掉了几轮的老设计。<bookmark mark='d'/>而且并没有证明说 AES 是伪随机置换。它的安全建立在全世界的密码分析者二十五年来的失败之上，分组"
        "密码一向就是这样赢得信任的。",
    # ------------------------------------------------------------------ Modes
    "Chapter ten. Modes of operation.": "第10章。工作模式。",
    "A block cipher encrypts sixteen bytes.":
        "分组密码加密十六个字节。工作模式说明怎样加密任意长度的消息。<bookmark mark='a'/>最直接的模式，电子密码本，把每一块单独加密。它是确定性的，"
        "所以按第五章的结论它不可能安全，我们的标志说明了原因：图中八十五种不同的块变成八十五种不同的密文块，位置不变。<bookmark mark='b'/>密码分组"
        "链接，1976年提出，在加密前把每个明文块和前一个密文块异或，从一个随机初始值开始。现在每一块都不同。<bookmark mark='c'/>计数器模式加密一个随机数"
        "接着一个块计数器，再把结果异或进明文。它把分组密码变成了流密码，就像第六章那样：各块可以并行处理，也可以单独解密任意一块。<bookmark mark='d'/>"
        "它有一条绝对的规则。永远不要在同一把密钥下用同一个随机数加密两条消息，否则你就造出了一个两次一密。",
    "CBC has its own trap,":
        "CBC 有它自己的陷阱，它显示了泄露的一点点信息怎样让一切土崩瓦解。<bookmark mark='a'/>消息被填充成整数个块；通常的规则是用 n 个字节填满最后一块，"
        "每个字节的值都是 n。<bookmark mark='b'/>解密一个块，就是分组密码的逆，再异或上前一个密文块。所以攻击者往前一块里异或进什么，解密后的明文里就"
        "逐位出现什么。<bookmark mark='c'/>现在假设服务器解密、检查填充，并以不同于其他错误的方式报告填充错误，不管是靠错误信息还是仅仅靠时间。"
        "<bookmark mark='d'/>攻击者发送一个篡改过的前一块，用一个猜测改变它的最后一个字节。<bookmark mark='e'/>只有当明文的最后一个字节变成了一，填充才"
        "有效，而这恰好在猜对时发生。<bookmark mark='f'/>至多两百五十六次尝试就揭开一个字节；然后攻击者瞄准两个二，再瞄准三个三，从右往左推进。"
        "<bookmark mark='g'/>Serge Vaudenay 在2002年描述了它，此后十年里，它的各种变体不止一次攻破了 SSL 和 TLS。",
    "We built the server and ran the attack.":
        "我们搭了服务器，跑了这个攻击。<bookmark mark='a'/>三个密文块，用攻击者从未见过的密钥在 AES 下加密。每次查询只问：填充有效吗？看明文一个字节"
        "一个字节地出现，从每一块的右边开始。<bookmark mark='b'/>它写着：PIN 等于四九二一；转账已获银行批准。<bookmark mark='c'/>六千四百一十二次查询，"
        "每字节约一百三十四次，两秒。换成恢复密钥，要试二的一百二十八次方次。AES 根本没有被攻击。<bookmark mark='d'/>缺陷在于先解密数据，再检查它是否"
        "真实。解决办法是完整性，那是下一章。",
    # ------------------------------------------------------------------ Integrity
    "Chapter eleven. Integrity.": "第11章。完整性。",
    "Encryption keeps a message secret.":
        "加密让消息保密，却不让它保持完整。<bookmark mark='a'/>这是一条付款指令，用计数器模式加密。攻击者读不了它，但假设他们知道它的格式。<bookmark "
        "mark='b'/>计数器模式把密钥流异或进消息，所以往密文里异或进什么，明文里就异或进同样的东西。攻击者在正确的位置异或进零零一零与九九一零之差。"
        "<bookmark mark='c'/>接收方解密，付给 Alice 九千九百一十美元，而不是十美元。不需要密钥。计数器模式、CBC 和一次一密都像这样可延展。<bookmark "
        "mark='d'/>保护需要另一种工具：消息认证码。发送方附上一个用密钥计算的标签，要求是：没有密钥的人，即使看过许多带标签的消息，也造不出任何一条"
        "没见过的消息的有效标签。",
    "The first MACs were built from block ciphers.":
        "最早的 MAC 用分组密码构造。<bookmark mark='a'/>CBC-MAC 从零 IV 开始，保留最后一个块作标签。对于固定消息长度，若分组密码是伪随机置换，可以证明安全。<bookmark mark='b'/>允许不同长度后，攻击者可以利用两个单块消息及标签。<bookmark mark='c'/>把第二条消息与第一条标签异或，再接到第一条消息后。链中的第一条标签相消，最终标签就是第二条的标签。<bookmark mark='d'/>我们的伪造通过验证。规范编码长度前缀可以修补这类问题；标准 CMAC 则特殊处理最后一块。<bookmark mark='e'/>另一种标准是1996年的 HMAC：先对内层密钥与消息哈希，再用外层密钥哈希其结果。它支持可变长消息，安全性依赖哈希构造的适当假设，广泛用于 API 请求签名和令牌。",
    "Combine encryption and a MAC, and in which order?":
        "把加密和 MAC 组合起来，顺序怎么选？<bookmark mark='a'/>Bellare 和 Namprempre 在2000年证明了组合定理：使用独立密钥，把 IND-CPA 加密与强不可伪造 MAC 组合。认证包含 IV 的完整密文，先验证标签，再解密。其他组合可能失败，填充预言机就是例子。<bookmark mark='b'/>现代 AEAD 模式同时提供认证与加密。GCM 使用计数器加密，并在二的一百二十八次方元素的域上，用秘密点 H 对多项式求值来计算认证标签，重新用到第28部分的代数。TLS 1.3 仅允许 AEAD 模式。<bookmark mark='c'/>我们的实现符合标准测试向量。<bookmark mark='d'/>同一 nonce 重复使用会给出关于 H 的方程，额外的记录或尝试可能排除候选并实现伪造。<bookmark mark='e'/>2016年调查发现一百八十四台 HTTPS 服务器重复使用 GCM nonce。<bookmark mark='f'/>ChaCha20 与 Poly1305 配对，后者用模二的一百三十次方减五的多项式。",
    # ------------------------------------------------------------------ Hashes
    "Chapter twelve. Hash functions.": "第12章。哈希函数。",
    "A hash function squeezes any input":
        "哈希函数把任意输入压缩成一个固定长度的短输出：SHA-256 给出两百五十六位。<bookmark mark='a'/>核心性质是抗碰撞：没有人能找到两个哈希值相同的"
        "不同输入。输入有无穷多个，所以碰撞一定存在；只是必须无法找到。<bookmark mark='b'/>通用攻击总是存在的：对随机输入求哈希，直到两个输出相同。按"
        "第17部分的生日悖论，这大约需要可能输出个数的平方根：二的 n 除以二次方。<bookmark mark='c'/>我们把 SHA-256 截短到十六、二十，直到三十二位，"
        "去找碰撞。平均值都落在预测线上。<bookmark mark='d'/>所以两百五十六位的哈希对碰撞提供一百二十八位的安全性，与 AES-128 相当。",
    "Real hash functions have broken,":
        "真实的哈希函数被攻破过，每一次都花了好几年才停止使用。<bookmark mark='a'/>MD5 诞生于1992年，输出一百二十八位，所以生日攻击需要二的六十四次方。"
        "2004年，王小云和她的同事利用它的内部结构找到了碰撞；如今一台笔记本几秒钟就能找到一个。<bookmark mark='b'/>2008年，研究者用 MD5 碰撞造出了一个"
        "流氓证书颁发机构；2012年，Flame 恶意软件用同样的思路伪造了一张微软的代码签名证书。<bookmark mark='c'/>SHA-1 在2017年倒下：两个不同的 PDF "
        "文件有同样的哈希，用了二的六十三次方次运算。到2020年，任意两份选定的文档都能以大约四万五千美元的计算量造成碰撞。<bookmark mark='d'/>对 SHA-256 "
        "或 SHA-3 还没有已知的攻击。但教训是敏捷性：把系统造得能在哈希函数被攻破之前更换它，而不是之后。",
    "How are hashes like SHA-256 built?":
        "像 SHA-256 这样的哈希是怎样搭成的？<bookmark mark='a'/>Ralph Merkle 和 Ivan Damgård 在1989年说明了怎样用一个压缩函数 f 对任意长度求哈希，f "
        "接受一个固定大小的状态和一个块。把它链起来：用消息长度填充消息，把各块逐一送进 f，输出最终状态。如果 f 抗碰撞，这条链也抗碰撞。<bookmark "
        "mark='b'/>但输出就是链的整个状态，所以任何拿到哈希值的人都能继续往下算。<bookmark mark='c'/>假设一台服务器用秘密密钥接上消息的哈希来认证请求。"
        "我们看到一个请求和它的标签。不知道秘密，我们接上服务器本会加上的填充，再接上 role 等于 admin，从标签处继续这条链。<bookmark mark='d'/>服务器"
        "接受了我们伪造的标签。2009年，这攻破了 Flickr 的 API，这也正是 HMAC 存在的原因。",
    "When SHA-1 began to crack,":
        "SHA-1 开始出现裂缝时，美国标准机构又举办了一场公开竞赛，2012年选中了 Bertoni、Daemen、Peeters 和 Van Assche 设计的 Keccak 作为 SHA-3。它的"
        "构造方式不同。<bookmark mark='a'/>状态有一千六百位，由一个固定的置换 f 打乱。<bookmark mark='b'/>状态分成速率部分和容量部分。吸收消息时，把每一块"
        "异或进速率部分，再施加 f。挤出哈希时，读出速率部分，施加 f，再读，要多少读多少。<bookmark mark='c'/>容量部分从不输出，也从不被消息直接触及。"
        "这隐藏的一半就是安全所在：攻击者无法从输出继续计算，所以长度扩展是不可能的。<bookmark mark='d'/>我们的 SHA-3 和我们的 SHA-256 一样，在每个测试"
        "上都与 Python 的库一致。我们的是纯 Python，库的是优化过的 C，速度的差别就在这里。",
    # ------------------------------------------------------------------ HashUses
    "Chapter thirteen. Hashes at work.": "第13章。哈希的用途。",
    "Collision resistance turns a hash into a commitment:":
        "抗碰撞性把哈希变成一种承诺：谁公布了一个哈希，谁就被绑定在它背后的数据上。Ralph Merkle 在1979年提出的树把这推广到许多项。<bookmark "
        "mark='a'/>对每一项求哈希；再把哈希两两配对求哈希；如此一直到单一的根。根固定了它下面的每一项：改动任何一项都会改变根，除非你能找到碰撞。"
        "<bookmark mark='b'/>现在，持有这棵树的服务器只需发送沿途的三个兄弟哈希，就能证明某一项，也就是修复溢出的那次提交，在树里。只知道根的验证者"
        "向上重新求哈希并比较。<bookmark mark='c'/>证明的长度是项数的对数。我们的证明通过验证；把那次提交改一个字符，重建的根就对不上了。<bookmark "
        "mark='d'/>这个结构在本系列后面随处可见：git 用这样的哈希为每次提交命名，证书透明日志把每张网站证书记在一棵这样的树里，ZFS 之类的文件系统用它"
        "为每个块做校验，区块链则把它们串成链。",
    "The same binding works for a single secret.":
        "同样的绑定也适用于单个秘密。<bookmark mark='a'/>Alice 和 Bob 想在电话里抛硬币。Alice 选了正面，发送一个长随机串接上她的选择之后的哈希。"
        "<bookmark mark='b'/>Bob 猜反面。<bookmark mark='c'/>Alice 公开随机串和她的选择；Bob 求哈希并核对。<bookmark mark='d'/>这个承诺是隐藏的：随机串"
        "让 Bob 无法简单地把两种可能的选择都哈希一遍。<bookmark mark='e'/>它也是绑定的：事后想声称是反面，Alice 需要一个碰撞。<bookmark mark='f'/>Manuel "
        "Blum 在1981年描述了电话抛硬币。承诺贯穿于密封投标拍卖，以及第27部分的零知识证明。",
    "Hashes also guard passwords,":
        "哈希也守护着密码，而这里的危险不是巧妙的攻击，而是快速的攻击。<bookmark mark='a'/>服务器永远不应存储密码，只存一个随机的盐，以及对盐和密码"
        "做的一个故意很慢的哈希。<bookmark mark='b'/>有了盐，每个猜测都必须对每个用户单独求哈希，预先计算的表也就毫无用处。2012年，LinkedIn 泄露了"
        "六百五十万个没有加盐的 SHA-1 哈希，其中大部分被破解。<bookmark mark='c'/>慢是一个可调的旋钮。我们测量过：一次 SHA-256 不到半微秒，所以在一个核"
        "上大约一天就能试遍所有八个小写字母的密码。PBKDF2 按当前指南的建议把哈希迭代六十万次，每次猜测要六分之一秒：登录时察觉不到，而那样的搜索要"
        "一千多年。<bookmark mark='d'/>但攻击者用的是有成千上万个核的显卡。内存困难函数，scrypt 和竞赛的获胜者 Argon2，每次猜测需要几兆字节内存，而那些"
        "核没有这么多内存。用其中一个。",
    # ------------------------------------------------------------------ Cryptanalysis
    "Chapter fourteen. Cryptanalysis.": "第14章。密码分析。",
    "How are ciphers like AES attacked,":
        "像 AES 这样的密码是怎样被攻击的，又是怎样被设计来抵抗的？我们用 Howard Heys 的一个教学用密码，它小到可以被攻破。<bookmark mark='a'/>十六位，"
        "四轮，每轮一次密钥异或、四个四位的 S 盒，以及一次线路置换。<bookmark mark='b'/>Biham 和 Shamir 在1990年发表的差分密码分析，追踪的不是值而是差分："
        "相差一个固定异或的输入对。密钥异或不改变差分。只有 S 盒改变它，而且并不均匀：这张表对每个输入差分，统计每个输出差分出现的次数。输入差分 B "
        "在十六种情况中有八种给出输出差分二。<bookmark mark='c'/>沿着线路，把可能性大的格子串过三轮，就得到一条路径：一个以十六分之八乘十六分之六、"
        "再乘十六分之六的平方的概率存活的差分。<bookmark mark='d'/>一千零二十四分之二十七。五千个选择的明文对中，大约一百三十对应当一路沿着它走到最后"
        "一轮。",
    "Now the attack.":
        "现在开始攻击。我们在一把未知的密钥下，加密五千对具有那个输入差分的选择明文。<bookmark mark='a'/>路径预言了最后一层 S 盒之前的差分。猜测送入两个"
        "活跃 S 盒的八个密钥位；在两个密文上撤销这两个 S 盒；统计有多少对呈现出预言的差分。<bookmark mark='b'/>对正确的猜测，路径上的那些对出现了：一百"
        "四十六对，预期是一百三十二。错误的猜测只看到偶然：最好的错误猜测得到八十。<bookmark mark='c'/>三分之一秒，八个密钥位就知道了；其余的密钥用同样"
        "的办法得出。<bookmark mark='d'/>IBM 的设计者在1974年就知道这种技术，Don Coppersmith 二十年后才公开，他们选择 DES 的 S 盒来抵抗它。<bookmark "
        "mark='e'/>松井充的线性密码分析追踪的是位的有偏异或而不是差分，用二的四十三次方个已知明文攻破了 DES。<bookmark mark='f'/>AES 在设计时就带着对付"
        "这两者的证明：它的混合保证任何四轮路径至少有二十五个活跃 S 盒，所以没有路径的概率能高于二的负一百五十次方。",
    "One more attack, on a tempting idea.":
        "再看一个攻击，针对一个诱人的想法。<bookmark mark='a'/>如果一把密钥太短，就用两把密钥加密两次。我们的玩具密码的密钥是十六位，这样就成了三十二位"
        "的密钥吗？<bookmark mark='b'/>不是。给定一个明文和它的密文，在每一把第一密钥下加密明文，把结果存起来。再在每一把第二密钥下解密密文，逐个去表里"
        "查。两者相符的地方，两半就在中间相遇了。Diffie 和 Hellman 在1977年指出了这一点：十三万一千次密码调用，而不是四十亿次。<bookmark mark='c'/>用"
        "第二个明文对，还有两组候选密钥存活：真的那一组，以及一个恰好两对都吻合的冒充者。第三对就能定论。<bookmark mark='d'/>所以双重 DES 几乎不比 DES "
        "强，这就是银行长期以来的权宜之计是三重 DES 的原因，它约有一百一十二位的安全性，最终在2023年被标准机构淘汰。",
    # ------------------------------------------------------------------ SideChannels
    "Chapter fifteen. Side channels, and bad randomness.": "第15章。侧信道与糟糕的随机数。",
    "Everything so far attacked the mathematics.":
        "前面攻击的是数学，真实系统还会通过时间、功耗和缓存泄露。<bookmark mark='a'/>逐字节比较 MAC 标签并在第一个差异处返回，是一个例子。<bookmark mark='b'/>我们用不同正确前缀长度的猜测测量比较时间。数值依赖这台机器与 Python 运行时。<bookmark mark='c'/>若能可靠分辨前缀长度，攻击者便可逐字节猜测，候选数量约为十六乘二百五十六。真实计时攻击通常需要重复测量与统计分析，而不是每个候选仅查询一次。<bookmark mark='d'/>第二个循环访问每对字节，把异或结果累积起来，最后才判断。它演示消除提前返回；Python 并不保证它的时间与秘密无关。Kocher 在1996年展示了对 RSA 和 Diffie-Hellman 的计时攻击。比较认证标签应使用标准实现 hmac.compare_digest。",
    "Timing leaks through memory too.":
        "时间也会通过内存泄露。<bookmark mark='a'/>快速的软件 AES 把 S 盒和 MixColumns 换成在四张各一千字节的表里查找，下标是明文字节与密钥字节的异或。"
        "一千字节是十六个缓存行，第9部分的单位。<bookmark mark='b'/>在同一台机器上运行的攻击者用自己的数据填满缓存，让 AES 运行，再给自己的访问计时："
        "AES 用过的那一行对攻击者来说变慢了，因为 AES 把它挤了出去。<bookmark mark='c'/>用的是哪一行，就暴露了明文字节与密钥字节异或的高四位。有了已知"
        "明文，这就是每个密钥字节的一半，后面的轮次给出其余部分。<bookmark mark='d'/>Bernstein，以及随后的 Osvik、Shamir 和 Tromer，在2005年和2006年用"
        "这种方法跨进程恢复了完整的 AES 密钥，这和 Spectre 在2018年利用的是同一种机制。<bookmark mark='e'/>修复方法：硬件 AES 指令，或者位切片代码，无论"
        "密钥是什么都访问同样的地址。<bookmark mark='f'/>还有功耗分析，透过智能卡的功耗读出密钥，一条轨迹接一条轨迹。",
    "The last failure is the most basic:":
        "最后一种失败最为基本：密钥从来就不是随机的。<bookmark mark='a'/>2006年，一位 Debian 维护者为了消除一个内存检查工具的警告，从 OpenSSL 里删掉了"
        "一行代码，而那一行正是把熵混入随机数生成器的地方。剩下的只有进程号：至多三万两千七百六十七个值。<bookmark mark='b'/>两年里，在 Debian 和 Ubuntu "
        "上生成的每一把 SSH 密钥和每一张证书都来自一张短短的列表，攻击者干脆把整张列表生成了出来。<bookmark mark='c'/>这是同一个错误的缩影：一把一百"
        "二十八位的 AES 密钥，用进程号作种子。我们依次试每个进程号，约两万三千次尝试后找到了密钥，实测耗时见图。一百二十八位的密钥，十五位的随机性。<bookmark "
        "mark='d'/>随机性也可能被蓄意破坏。Dual EC DRBG 是2006年标准化的一个生成器，用了两个来历不明的椭圆曲线常数；知道它们之间关系的人就能预测它的输出。"
        "它在2014年被撤回。<bookmark mark='e'/>规则是：随机数只取自操作系统的生成器，它收集真正的熵，再用 ChaCha20 这样的密码加工，别处一概不用。",
    # ------------------------------------------------------------------ Frontier
    "Chapter sixteen. The frontier:": "第16章。前沿：证明、量子攻击者与轻量级密码。",
    "The theory in this part has a remarkable shape.":
        "这一部分的理论有一个了不起的形状。<bookmark mark='a'/>从任何单向函数，也就是容易计算、难以求逆的函数，可以造出伪随机生成器、伪随机函数和伪随机"
        "置换、安全的加密和 MAC、承诺，甚至数字签名。而它们中的每一个又能反过来给出一个单向函数。Impagliazzo 把这个世界称为迷你密码国：整个对称密码学"
        "取决于一个假设，成则俱成，败则俱败。<bookmark mark='b'/>但单向函数蕴含 P 不等于 NP，所以证明它们存在，就会解决第26部分的问题，而且不止于此。"
        "<bookmark mark='c'/>2020年，刘彦屹和 Rafael Pass 找到了一个出人意料的等价条件：单向函数存在，恰好当一个关于字符串可压缩性的问题，即时间有界的"
        "柯尔莫哥洛夫复杂度，在平均意义下有一点难。密码学和信息论原来是同一个问题。<bookmark mark='d'/>与此同时，我们实际使用的密码根本不是用单向函数"
        "造的。人们猜想 AES 是伪随机置换，唯一的证据是还没有人攻破它。",
    "Public-key cryptography falls to a large quantum computer,":
        "公钥密码学会被大型量子计算机攻破，第30部分会讲到。对称密码学的处境好一些。<bookmark mark='a'/>Grover 的算法，第53部分会搭建它，用大约二的 k 除以"
        "二次方步量子运算搜索二的 k 次方个密钥：一个平方根。<bookmark mark='b'/>但这些步骤必须一步接一步地执行。把搜索分到许多台机器上，只能按机器数的平方"
        "根加速，而且每一步都需要经过纠错的量子硬件。<bookmark mark='c'/>所以标准机构仍然认为 AES-128 够用，而对需要保存几十年的秘密，AES-256 是稳妥的"
        "选择。<bookmark mark='d'/>一个更奇特的威胁来自 Simon 的算法，它能找出隐藏的周期。从2010年起，研究者用它在多项式时间内攻破了三轮 Feistel 网络、"
        "Even-Mansour 密码、CBC-MAC 以及 GCM 的认证。<bookmark mark='e'/>前提是：攻击者必须能在输入的叠加态上运行带密钥的密码，而远程服务器从不允许这样做。"
        "<bookmark mark='f'/>哪些设计连这也能经受住，一次真实的量子攻击要花多少代价，都是活跃的研究问题。",
    "Two other frontiers meet in one shape.":
        "另外两个前沿汇合于同一个形状。<bookmark mark='a'/>密钥交替密码异或一把密钥，施加一个固定的公开置换，再异或另一把密钥，如此重复。AES 就是这种形状。"
        "<bookmark mark='b'/>Even 和 Mansour 在1991年证明，如果置换是真正随机的，单独一轮在生日界以内是安全的。<bookmark mark='c'/>2014年，陈杉和 John "
        "Steinberger 证明了 t 轮的确切安全性：大约二的 t 乘 n 除以 t 加一次方次查询，随着轮数增加逼近完整的密钥长度。<bookmark mark='d'/>差距在于：真实"
        "密码的轮不是随机置换，所以这些证明解释了设计，却不能担保它。<bookmark mark='e'/>同样的思路推动着轻量级密码学。美国标准机构在2023年选中的 Ascon，"
        "是一个包着三百二十位置换的海绵结构，小到几千个逻辑门就能实现。<bookmark mark='f'/>它面向的是传感器、植入设备和标签，它们的功耗预算以微瓦计。",
    "Six open problems.":
        "六个未解决的问题。<bookmark mark='a'/>单向函数究竟是否存在。<bookmark mark='b'/>能否用某个 NP 完全问题的最坏情况困难性造出单向函数，使得攻破一个"
        "密码就意味着能解比如可满足性问题的每一个实例。已知的障碍表明，普通的证明做不到这一点。<bookmark mark='c'/>是否有人能以明显快于暴力搜索的速度攻击"
        "完整的 AES。<bookmark mark='d'/>把纠错算进去之后，量子密钥搜索真正要花多少代价。<bookmark mark='e'/>差分路径聚集得有多严重：设计者为最好的单条"
        "路径定界，但攻击者能从起点和终点相同的每一条路径获益，而对真实的密码，没有人能算出这个和。<bookmark mark='f'/>以及不可区分混淆，它能让一个程序"
        "公开发布而其中的秘密无法读出，2021年终于用经过充分研究的假设构造了出来，它能否快到可以实用。<bookmark mark='g'/>这一部分的研究题取第五个问题的"
        "一个可计算的小情形。",
    # ------------------------------------------------------------------ Outro
    "What we built in this part.":
        "这一部分我们搭建了什么。靠计数和爬山攻破的替换密码，以及用重合指数攻破的维吉尼亚密码。模拟的 Enigma，以及 Rejewski 的定理：接线板藏不住循环"
        "结构。Shannon 的完美保密及其代价。伪随机生成器、伪随机函数和伪随机置换，还有 Feistel 网络。从零写出、与标准一致的 AES，它的雪崩，以及让它能"
        "安全使用的工作模式和 MAC，外加说明原因的填充预言机。还有哈希函数、生日界，以及各种攻击：差分、计时，和一把从来不随机的密钥。",
    "Where this comes back.":
        "这些内容在哪里还会出现。第30部分加入公钥，然后我们的两台机器用这一部分的认证加密和 HMAC 跑一次 TLS 1.3 握手；它的证书记录在 Merkle 树里。"
        "第34部分的文件系统用 Merkle 树为每个块做校验。第38部分的区块链是哈希链。第41部分的 git 用哈希为每个对象命名。第55部分则回到密码、由 HMAC "
        "构成的一次性验证码，以及通行密钥。",
    "In practice.":
        "实践中。永远不要自己发明密码、模式或协议；用 TLS、libsodium 这样的库，或你所用平台的认证加密。永远不要重复使用随机数；如果你保证不了，就用"
        "专门设计来经受这种误用的模式。用 Argon2 或 scrypt 存储密码，每个用户一个盐。用 HMAC 给令牌签名，用常数时间比较标签。随机数只取自操作系统。",
    "Six problems, with full solutions in the part's notes.":
        "六道习题，完整解答见本部分的笔记。可以在任何一道上暂停。第五道是动手题：攻击你自己的服务器，然后修好它。最后一道标着星号，是研究题：随着轮数"
        "增加，路径聚集得有多严重，即使对这个玩具密码的更大的同类也还不知道，笔记里说明了从哪里入手。",
    "Next time: public keys.":
        "下一次：公钥。这一部分的一切都假定双方已经共享一把密钥。第30部分展示两个素不相识的人怎样在众目睽睽之下商定一把：Diffie 与 Hellman 的交换、从零"
        "搭建的 RSA、椭圆曲线，以及我们两台机器之间一次完整的 TLS 握手，最后是有望经受住量子计算机的格。第30部分，公钥。",
    "The books and papers this part follows are on screen and in the notes.":
        "这一部分所依据的书和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
