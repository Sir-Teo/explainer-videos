"""Chinese narration for cs38: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第38部分：分布式系统（一）：达成一致"

CHAPTERS = {
    "Hook": "五台 Pebble，一份日志",
    "Generals": "1. 部分失效",
    "Time": "2. 没有时钟的时间",
    "Snapshot": "3. 快照",
    "Models": "4. 模型与共识",
    "Flp": "5. FLP",
    "Paxos": "6. Paxos",
    "Raft": "7. Raft",
    "OurRaft": "8. 受到攻击的我们的 Raft",
    "Byzantine": "9. 拜占庭将军",
    "Nakamoto": "10. 中本聪共识",
    "Frontier": "11. 前沿：证明与攻破",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Next time, Part 39: Distributed systems, scale.":
        "下一次，第39部分：分布式系统，规模。<bookmark mark='a'/>复制与法定人数，两阶段提交，以及它为什么可能永远阻塞；<bookmark mark='b'/>精确表述的 CAP 定理；<bookmark mark='c'/>还有用原子钟换取一致性的 Spanner。<bookmark mark='d'/>而那个作业将在十六台 Pebble 上运行，其中一台会在中途崩溃：账本第十五行。",
    "Your car makes a strange noise. At the garage, of course, it purrs.":
        "你的车有怪声。到了修车厂，它偏偏安静得很。<bookmark mark='a'/>师傅绕着街区开了十圈，什么也没听见。<bookmark mark='b'/>原来，要在寒冷的早晨、油箱加满、向左转弯，三样凑齐了，才会响。<bookmark mark='c'/>一群计算机里最糟的故障，就是这样藏着的。你要怎么才能把它们全找出来？",
    "A website lets the public vote on a name for a ship.":
        "一个网站让大家投票给一艘船起名。<bookmark mark='a'/>有个人开了一千个账号，赢了。<bookmark mark='b'/>在开放的互联网上，你看不见屏幕后面是谁。<bookmark mark='c'/>那就让每一票都要付出一小时的难题。这样一千票就要一千小时，不管你用什么名字。用这样的选票，能造出什么来？",
    "You were ill, so you ask two classmates when the essay is due.":
        "你生病了，于是问两个同学作文什么时候交。<bookmark mark='a'/>一个说星期二。另一个说星期四，还发誓老师就是这么说的。<bookmark mark='b'/>是哪个朋友在瞎编？<bookmark mark='c'/>还是老师对他们说了不同的话？你查不出来。要问多少个人，一个说谎的人才不再要紧？",
    "You wouldn't trust a car because its drawings look right.":
        "你不会因为图纸看着没问题就信任一辆车。<bookmark mark='a'/>总得有人开着它去撞墙。<bookmark mark='b'/>可撞一堵墙，说明不了它在冰上打滑会怎样。<bookmark mark='c'/>于是你用一千种方式去撞。还要撞一辆少了零件的车，好确认你的测试真能发现问题。我们的五台计算机，马上就要受到同样的对待。",
    "Five people are on a phone call, and the one running it drops out.":
        "五个人在开电话会议，主持的那个人忽然掉线了。<bookmark mark='a'/>有两个人同时开口。出于礼貌，又都停下。<bookmark mark='b'/>然后又在同一刻开口，又同时停下。<bookmark mark='c'/>最后，其中一个碰巧少等了一会儿，会就继续开下去了。需要选出新领导者的计算机，也会这样卡住。",
    "A club has five members, who are rarely all in the room. Their rule is that nothing is decided unless three agree.":
        "一个俱乐部有五名成员，很少能全都到场。他们的规矩是：至少三个人同意，才算决定。<bookmark mark='a'/>星期一，三个人定下了俱乐部的名字。<bookmark mark='b'/>星期二，来的是另外三个人。可总共只有五名成员，必定有人两次都在。<bookmark mark='c'/>而这个人可以说：等等，我们已经有名字了。",
    "Three friends vote by post: the sea, or the mountains?":
        "三个朋友通过邮寄投票：去海边，还是去山里？<bookmark mark='a'/>你寄出了自己的票，也收到了另外一封。现在是一比一。<bookmark mark='b'/>第三封迟迟不到。不等它就决定，收到了那封信的朋友可能会做出相反的决定。<bookmark mark='c'/>等它，它可能永远不来。总该有个聪明的规则能解开这个局吧？",
    "You sit down to play cards with strangers.":
        "你坐下来和几个陌生人打牌。<bookmark mark='a'/>发第一手牌之前，有几件事你想先弄清楚。会不会有人打到一半就走？<bookmark mark='b'/>一个人可以想多久，你才不再等他？<bookmark mark='c'/>会不会有人作弊？<bookmark mark='d'/>每个答案都会改变一场公平的牌局能保证什么。一群计算机也是这样。",
    "Count everybody in a school, in the middle of break.":
        "课间的时候，数一数学校里有多少人。<bookmark mark='a'/>你一间一间地数，数过的人又走进了下一间，你把他数了两遍。<bookmark mark='b'/>另一个人正在走廊里，根本没被数到。<bookmark mark='c'/>你可以让所有人站住别动。银行可不行。它得在钱还在流动的时候把钱数清楚。",
    "Two people put their photos of one birthday party together.":
        "两个人把同一场生日会的照片放到一起。<bookmark mark='a'/>按一台相机的时间，八点零一分蜡烛已经灭了。<bookmark mark='b'/>按另一台的时间，八点零三分蜡烛还亮着。<bookmark mark='c'/>所以有一只表错了。但这两张的先后你照样排得出来：蜡烛总是先燃着，后熄灭。计算机能不能也这样，干脆不看钟？",
    "You text a friend: are you still coming? Nothing comes back.":
        "你给朋友发消息：还来吗？没有回音。<bookmark mark='a'/>也许手机没电了。也许正在开车。也许回复了，可回复丢了。<bookmark mark='b'/>从你这边看，全都一模一样。<bookmark mark='c'/>可你还是得决定要不要出门。一台等着另一台计算机的计算机，整天就卡在这个处境里。",
    "There are three ways to look for a fault like that, and people use all of them.":
        "要找出这样的故障有三种办法，大家三种都用。<bookmark mark='a'/>检查模型。亚马逊的工程师用一种叫 TLA plus 的语言描述了 S3、DynamoDB 等系统，再让程序去搜可能发生的情形。它找到了评审和测试都漏掉的错误。其中一个需要三十五步，顺序分毫不差。<bookmark mark='b'/>测试真家伙。Kyle Kingsbury 的 Jepsen 在真实的数据库下面切断网络，再检查它们的回答。在一长串文档里保证过不会出错的系统中，它找到了丢失的写入和过时的读取。<bookmark mark='c'/>或者证明程序本身。2015年，Verdi 和 IronFleet 两个项目验证了能实际运行的 Raft 和 Paxos，每一行代码要配好几行证明。<bookmark mark='d'/>我们自己的测试说明了前两种为什么难。图8的错误在一千次随机风暴里只露面一次。忘记投票的错误从未出现，直到我们瞄准了下手，才在八十七次运行里暴露。",
    "Lamport's clocks turn this into numbers.":
        "Lamport 时钟把它变成数字。<bookmark mark='a'/>每个进程有一个计数器，每发生一个事件就加一。每条消息都带着发送方的计数，接收方跳到它后面：取两者中较大的，再加一。<bookmark mark='b'/>所以如果 a 先于 b 发生，a 的数字就更小。数字相同时按进程编号排，所有进程就得到同一个顺序，足够造出一把不需要中央服务器的锁。<bookmark mark='c'/>但反过来不成立。在两百次随机运行里，彼此没有先后的事件对，几乎每次也拿到了不同的数字，两万三千对里有一万九千对。数字小，不等于更早。",
    "First, the obvious approach: set every clock from a good one, over the network.":
        "先看最直接的办法：通过网络，用一个好钟去校准每个钟。<bookmark mark='a'/>客户端记下请求发出的时刻 t0。服务器记下请求到达的时刻 t1，和回复发出的时刻 t2。客户端再记下回复到达的时刻 t3。<bookmark mark='b'/>如果去程和回程一样久，这个平均值就是两个钟差多少，这个差就是往返时间。<bookmark mark='c'/>真实偏差是五秒、单程各四十毫秒时，答案分毫不差。但如果请求走了七十毫秒、回复只走十毫秒，就会偏三十毫秒，而客户端能测到的任何东西都看不出来。<bookmark mark='d'/>所以这样校准的钟，在互联网上能准到毫秒，在局域网上能准到微秒。很有用，但两件几乎同时的事谁先谁后，它说不出来。",
    "A program on a single computer never has to think about three things.":
        "单台计算机上的程序从来不用考虑三件事。<bookmark mark='a'/>部分失效：有些机器崩溃了，其余的还在跑，得决定没有它们该怎么办。<bookmark mark='b'/>没有共同的时钟：每台机器的钟都会漂移，一天差上几秒，所以两台机器连现在几点都说不到一块儿去。<bookmark mark='c'/>等待没有上限：一条消息要走多久都有可能。这叫异步。<bookmark mark='d'/>我们在这里造的每样东西，都是与这三个事实共处的办法；每条不可能性定理，都是把其中一个说精确了。",
    "Protocols fast enough to use came much later.":
        "快到能实际使用的协议，很久以后才出现。<bookmark mark='a'/>1999年，Miguel Castro 和 Barbara Liskov 的 PBFT 运行了一个能容忍说谎副本的文件系统，速度几乎和普通的一样。就是我们刚才走过的那个。如果主副本行为不端，就用视图更换把它换掉。但每个人都要和每个人通信，消息数按 n 的平方增长。<bookmark mark='b'/>在2019年的 HotStuff 里，大家都把票发给领导者，由它合成一个签名，所以消息数只按 n 增长。一百个副本时，OM 需要十的六十六次方条消息，PBFT 大约两万条，HotStuff 六百条。",
    "How safe is a payment with z blocks on top of it?":
        "上面压了 z 个区块的付款有多安全？<bookmark mark='a'/>攻击者偷偷挖一条不含这笔付款的链，然后赛跑着要超过去。如果他占算力的 q，每个新区块属于他的概率就是 q。每一步的赔率都对他不利，落后 k 个区块时，追上的概率是 q 比 p 的 k 次方。<bookmark mark='b'/>Nakamoto 的论文在这里用了近似。2014年，Meni Rosenfeld 算出了精确答案，我们模拟的二十万次赛跑也与之相符。面对百分之十的攻击者和六个区块，风险不是万分之二，而是万分之六。<bookmark mark='c'/>要把风险降到千分之一，对付百分之十的算力需要六个区块，百分之三十需要三十二个，百分之四十需要一百三十三个。你永远不能完全确定，但每多等一个区块，就安全得多。",
    "The limit is exact. <bookmark mark='a'/> Why not three f generals with f traitors? Split them into three groups, and let one general stand in for each group. That would solve the case of three generals and one traitor, and we've just seen that nobody can. <bookmark mark='b'/> With three f plus one, our algorithm always works, though the number of messages grows as n to the power f plus one. <bookmark mark='c'/> Signatures change everything. A traitor can't forge what the commander signed, so agreement is possible with any number of traitors. <bookmark mark='d'/> When messages can take any time at all, three f plus one holds for every protocol. To survive one liar you need four machines. To survive two, seven.":
        "这个界限是精确的。<bookmark mark='a'/>为什么三f个将军对付不了f个叛徒？把他们分成三组，每组由一位将军代表。那就等于解决了三个将军、一个叛徒的情形，而我们刚看到，没有人做得到。<bookmark mark='b'/>有三f加一个将军，我们的算法总能成功，只是消息数按 n 的 f 加一次方增长。<bookmark mark='c'/>签名改变了一切。叛徒伪造不了指挥官签过的东西，所以不管有多少叛徒，都能达成一致。<bookmark mark='d'/>如果消息要走多久都没有限制，三f加一对每一种协议都成立。要挺过一个说谎者，需要四台机器。挺过两个，需要七台。",
    "When is an entry safe? <bookmark mark='a'/> When the leader that created it has stored it on a majority of servers. Then it counts as committed, and every server carries it out, in order. <bookmark mark='b'/> It has to survive a change of leader, and the voting rule sees to that. A server votes only for a candidate whose log is at least as up to date as its own. A winner needs a majority, the entry is on a majority, and so some voter has it. Then the winner has it too. <bookmark mark='c'/> There is one trap, Figure 8 in the paper. A leader mustn't commit an entry from an earlier term just by counting copies. It can be on a majority and still be overwritten later. The leader has to commit one of its own first, and the old ones follow. <bookmark mark='d'/> We planted exactly that bug in our Raft. In a thousand random storms it showed once: a later leader was missing a committed entry. The bug is real, and random testing barely finds it.":
        "一条日志什么时候算安全？<bookmark mark='a'/>当创建它的领导者把它存到了多数服务器上。这时它就算已提交，每台服务器都按顺序执行它。<bookmark mark='b'/>它必须挺过领导者的更换，投票规则负责这件事。一台服务器只投给日志至少和自己一样新的候选者。获胜要多数票，这条日志又在多数服务器上，所以总有一个投票者有它。那么获胜者也有它。<bookmark mark='c'/>有一个陷阱，就是论文里的图8。领导者不能只靠数副本，就提交更早任期的日志。它可能已经在多数服务器上，后来仍被覆盖。领导者得先提交一条自己任期的，旧的才随之提交。<bookmark mark='d'/>我们在自己的 Raft 里故意埋下了这个错误。一千次随机风暴里，它只露出过一次：后来的一位领导者少了一条已提交的日志。错误是真的，而随机测试几乎找不到它。",
    "In 1989 Leslie Lamport wrote Paxos up as the tale of a parliament on an imaginary Greek island. It baffled readers so well that the paper took nine years to appear. Here it is plainly. Some processes propose values, and five others, the acceptors, vote.":
        "1989年，Leslie Lamport 把 Paxos 写成了一个虚构希腊小岛上的议会故事。读者被弄得一头雾水，论文过了九年才发表。这里直白地讲一遍。一些进程提出值，另外五个叫接受者，负责投票。<bookmark mark='a'/>第一阶段。提议者选一个比自己用过的都大的编号，请每个接受者做准备。<bookmark mark='b'/>没有承诺过更高编号的接受者，承诺忽略所有更低的。它还要报告自己上一次接受的提议，如果有的话。<bookmark mark='c'/>拿到多数派的承诺，第二阶段开始。只要有人报告过，提议者就必须提出其中编号最高的那个值。一个都没有报告，才能提自己的。<bookmark mark='d'/>接受者表示同意，除非它们后来又承诺了更高的编号。一旦多数派在同一个编号里接受了某个值，它就被选定了。",
    "Here is Ben-Or's protocol at work.":
        "来看 Ben-Or 的协议怎样工作。<bookmark mark='a'/>每个阶段，每个进程都说出自己手里的值。如果多数人说的一样，这个值就被提议。如果超过 f 个进程提议它，就做出决定。哪怕只看到一个提议，你也改用它。一个都没看到，就抛硬币。等到足够多的硬币碰巧一致，下一阶段就能决定。<bookmark mark='b'/>我们跑了两千次，五个进程，其中两个崩溃，延迟随机。平均用了四轮。四分之三的运行在五轮之内结束，最长的一次用了二十七轮。<bookmark mark='c'/>它从未出现分歧，也总能结束。但没有人能说出一个永远够用的轮数，正如 FLP 所说。",
    "The proof has two steps. <bookmark mark='a'/> First: some starting point is undecided. Line up the inputs, from all zeros to all ones, changing one process at a time. The first must end in zero and the last in one, so somewhere two neighbours differ. But they differ in one process's input only. Crash that process at the very start, and nobody can tell the two apart. So at least one of them was undecided after all. We saw three of those in our table. <bookmark mark='b'/> Second: from an undecided point, whichever message is waiting, the opponent can deliver it and still be somewhere undecided. If not, there would be one critical step. But steps on different processes can be swapped without changing the result, and a step on one process can be hidden by crashing it. <bookmark mark='c'/> So start undecided, and keep delivering the oldest message. Every message arrives. Nobody is silenced. And nobody ever decides.":
        "证明分两步。<bookmark mark='a'/>第一步：总有某个起点是未定的。把输入排成一列，从全零到全一，每次只改一个进程。第一个必定以零告终，最后一个必定以一告终，所以某处有两个相邻的不同。但它们只差一个进程的输入。让那个进程一开始就崩溃，就没有人能分清这两个。所以其中至少有一个其实是未定的。我们在表里见过三个。<bookmark mark='b'/>第二步：从一个未定的点出发，不管哪条消息在等着，对手都能把它送到，并且仍然停在某个未定的地方。否则就会有一个关键步骤。可是，不同进程上的步骤交换顺序，结果不变，而同一个进程上的步骤，让它崩溃就能掩盖。<bookmark mark='c'/>于是从未定出发，不断送出最早的那条消息。每条消息都会到达。没有人被封口。也没有人做出决定。",
    "The proof rests on one idea.":
        "证明只靠一个想法。<bookmark mark='a'/>把某一刻的一切冻结：每个进程知道什么，还有哪些消息在路上。这叫一个配置。<bookmark mark='b'/>从这里出发，也许每一种未来都以零告终。也许每一种未来都以一告终。也许两种都还有可能，这时的配置叫做双价的：还没有定下来。<bookmark mark='c'/>一个能用的协议，必定在某一步从未定变成已定。定理设想了一个对手，他只能控制消息到达的顺序，并且可以让一个进程崩溃。定理证明，这个对手总能躲开那一步。",
    "Both halves can be proved.":
        "两半都能证明。<bookmark mark='a'/>先看为什么 f 加一轮就够。最多崩溃 f 次，所以至少有一轮没有崩溃。在那干净的一轮里，每个人都听到了所有人的全部消息。从此所有集合都相同，大家选出同一个最小值。<bookmark mark='b'/>再看为什么 f 轮太少。每一轮都让一个进程在只告诉了另外一个进程之后崩溃。小心地安排，就得到一长串运行。一头是所有人都从零开始，另一头是所有人都从一开始，而每次运行在某个正确的进程看来都和相邻的那次一样。可是在这条链的某处，必有两个相邻的运行做出不同的决定。<bookmark mark='c'/>所以，即使有完美的时钟，挺过 f 次崩溃也要 f 加一轮。没有时钟，情况还要糟得多。",
    "The second choice is how time behaves.":
        "第二个选择是时间如何表现。<bookmark mark='a'/>在同步系统里，消息要走多久、机器能有多慢，都有已知的上限。所以少了一条消息，就说明有人崩溃了。在异步系统里没有任何上限，慢的机器和死的机器看起来一模一样。部分同步在两者之间：上限是有的，但你不知道是多少，或者要到某个未知的时刻之后才成立。那就是状态好的时候的互联网。<bookmark mark='b'/>实际上，时间问题归结为一个故障检测器：它会说，我觉得那台机器死了，而且它可能说错。Tushar Chandra 和 Sam Toueg 找到了仍能让共识成为可能的最弱的一种。它只需要做到：最终不再怀疑某一台正确的机器。",
    "One counter wasn't enough, so keep several. Each process keeps a row of counters, one for every process: how many of their events it has heard about. That is a vector clock, from 1988.":
        "一个计数器不够，那就多记几个。每个进程保存一排计数器，每个进程一个：它听说过对方的多少个事件。这叫向量时钟，出自1988年。<bookmark mark='a'/>每发生一个事件，进程就把自己那一格加一。消息到达时，它比较两排数字，每个位置都留下较大的那个。<bookmark mark='b'/>现在，a 先于 b 发生，当且仅当 a 的那一排没有一处比 b 的大，并且至少有一处更小。为什么？a 自己那一格记着 a 的进程走到了哪一步。只有某一串消息把这个数带了过去，b 的那一排才可能出现它。<bookmark mark='c'/>我们在两百次随机运行、四万两千对事件上检验过。每一次都对。",
    "Here is the proof, and it's short.":
        "证明在这里，而且很短。<bookmark mark='a'/>假设有一套规则真能保证：要么都进攻，要么都不进攻。<bookmark mark='b'/>在两人最终都进攻的所有情形里，挑出用信最少的一种。把这个数记作 k。<bookmark mark='c'/>现在丢掉最后一封信。寄信的人看到的和之前一模一样，所以他照样进攻。按照保证，收信的人也必须进攻。可这样只用了 k 减一封信，比最少的还少。<bookmark mark='d'/>唯一的出路是 k 等于零，而一封信都没有，哪位将军也不可能知道对方的计划。<bookmark mark='e'/>所以，没有哪封信能让事情变得确定。真实的系统，比如承载网页的 TCP，满足于“很可能”，剩下的交给超时。",
    "Five computers each keep a copy of your bank balance.":
        "五台计算机各存着一份你的银行余额。<bookmark mark='a'/>其中一台不回应了。它是死了，还是只是慢？你分不出来。<bookmark mark='b'/>现在它们之间的线路被切断，成了两组，各自都认定另一组已经没了。<bookmark mark='c'/>如果两边都让你取钱，你就能把钱花两次。如果两边都不让，你就一分也花不了。<bookmark mark='d'/>那么，随时可能坏掉的机器，怎么能就任何事达成一致？我们造五台，然后尽情折腾它们。",
    # ------------------------------------------------------------------ s01_hook
    "Five Pebbles keep one log of commands between them, a":
        "五台 Pebble 共同维护一份命令日志，也就是一份复制日志，并且对其中的每一条都达成一致。其中一台是领导者，其余的是追随者。<bookmark mark='a'/>这是它们生活中的九秒钟，而我们在这期间使尽坏招。在一点"
        "五秒时，我们让领导者崩溃。不到五分之一秒，其余几台就察觉了，举行选举，由一位新的领导者接着干下去。<bookmark mark='b'/>在三秒时，我们把网络切成两半：一边两台 Pebble，另一边三台，而这三台里有一台"
        "已经宕掉。哪一边都没有多数派，所以哪一边都提交不了任何东西，其中一边的候选者一次又一次地发起选举，全是徒劳。<bookmark mark='c'/>我们修复网络，重启死掉的机器，再让另一位领导者崩溃。每一次，幸存者们都达"
        "成一致。<bookmark mark='d'/>在这次运行中，它们历经十五个领导任期，提交了二百三十六条命令，我们所知的每一项检查都通过了。像这样的随机风暴，我们跑了一千次。没有一次破坏了一致性。",
    "And yet there is a theorem that says this is impossible.":
        "然而，有一条定理说，这是不可能的。<bookmark mark='a'/>Leslie Lamport 曾经这样定义分布式系统：在这样的系统里，一台你甚至不知道其存在的计算机出了故障，就能让你自己的计算机无法使用。"
        "<bookmark mark='b'/>1985 年，Michael Fischer、Nancy Lynch 和 Michael Paterson 证明了：如果消息可以被无限期地延迟，而且哪怕只有一台机器可能崩溃，那么没"
        "有任何确定性协议能保证机器们在哪怕一个比特上达成一致。<bookmark mark='c'/>可这五台 Pebble 还是达成了一致。那么，它们放弃了什么？这就是这一部分要讲的故事。",
    "This is Part 38 of Computer Science, Built: Distributed":
        "这是计算机科学，从零搭建，第38部分：分布式系统，达成一致。<bookmark mark='a'/>我们从两位可以证明无法协同行动的将军讲起，再讲没有时钟可读时的时间：Lamport 时钟、向量时钟，以及一个永不停止的系"
        "统的快照。我们定义共识，在时间有保障时用 f 加一轮解决它，并且和 Fischer、Lynch、Paterson 一起证明：时间没有保障时，共识无法得到保证。然后是绕过去的办法：随机性、故障检测器、部分同步；Paxos "
        "和 Raft，连同它们的证明；我们自己的 Raft，被攻击了一千次；最后是叛徒，从拜占庭将军一直到 Bitcoin。",
    # ------------------------------------------------------------------ s02_generals
    "Chapter one. Partial failure.":
        "第一章。部分失效。",
    "A program on one computer never has to think about three":
        "单台计算机上的程序从来不必考虑三件事，而每个分布式程序都必须考虑。<bookmark mark='a'/>部分失效：一些机器崩溃了，其余的还在继续运行，而剩下的这些必须在没有它们的情况下决定该做什么。"
        "<bookmark mark='b'/>没有全局时钟：每台机器的时钟都会漂移，幅度是百万分之几十，一天差上好几秒，所以两台机器连现在几点都无法达成一致。<bookmark mark='c'/>还有异步：一条消息可以花任意"
        "长的时间才到达。等一个迟迟不来的回复，你没法分辨对方机器是死了，还是只是慢。<bookmark mark='d'/>这一部分里的每个协议，都是与这三个事实共处的一种方式；而其中的每条不可能性定理，都是把其中一个事实精确地"
        "表述出来。",
    "Jim Gray told the problem as a story in 1978. Two generals":
        "Jim Gray 在 1978 年把这个问题讲成了一个故事。两位将军驻扎在两座山头上，中间的山谷里是敌军。联手，他们能赢；单独进攻，谁都会被消灭。他们只能靠信使通信，而任何一个信使都可能被俘。"
        "<bookmark mark='a'/>将军 A 送出消息：拂晓进攻。但 A 在知道 B 收到消息之前不能进攻，所以 B 必须回复。接着，B 在知道自己的回复已经送达之前也不能进攻，所以 A 必须确认这条回复。"
        "<bookmark mark='b'/>如此往复，永无止境。<bookmark mark='c'/>无论最后一条消息是什么，它的发送者都不知道它是否送到了。<bookmark mark='d'/>派出许多信使，能让成功的"
        "可能性很大：如果十个里有一个被俘，派六个信使，全部丢失的概率只有百万分之一。但很可能并不等于确定，而这条定理说，确定是不可能的。",
    "The proof is an induction on messages. <bookmark mark='a'/>":
        "证明是对消息数做归纳。<bookmark mark='a'/>假设某个协议确实能保证：要么双方都进攻，要么都不进攻。<bookmark mark='b'/>看一次双方都进攻、且所用消息尽可能少的运行：用了 k 条。"
        "<bookmark mark='c'/>现在设想最后一条消息丢了。它的发送者看到的和之前完全一样，所以它仍然进攻；于是，为了让保证成立，接收者也必须进攻。但这就是一次只用了 k 减一条消息、双方都进攻的运行：比最少还少。"
        "<bookmark mark='d'/>唯一的出路是 k 等于零，而没有任何消息，哪位将军都不可能知道对方的计划。<bookmark mark='e'/>没有哪一条消息能成为让一致变得确定的那一条。真实的协议，比如 TC"
        "P 的握手和它的关闭，满足于很可能，剩下的交给超时。",
    # ------------------------------------------------------------------ s03_time
    "Chapter two. Time without a clock.":
        "第二章。没有时钟的时间。",
    "First, the obvious approach: set every clock from a good":
        "先看最直接的办法：用一台好时钟去校准所有时钟。David Mills 的网络时间协议，就在整个互联网上做这件事。<bookmark mark='a'/>客户端记下它发出请求时的时间，t 零；服务器记下收到请求的时间，t "
        "一，以及回复的时间，t 二；客户端记下回复到达的时间，t 三。<bookmark mark='b'/>如果去程和回程花的时间相等，两台时钟之间的偏差就是这个平均值，而往返时间就是这个差。"
        "<bookmark mark='c'/>真实偏差是五秒、单程各四十毫秒时，估计是精确的。但如果请求花了七十毫秒、回复花了十毫秒，估计就差了三十毫秒，而客户端能测量的任何东西都揭示不了这一点。"
        "<bookmark mark='d'/>这样校准的时钟，在互联网上能准到毫秒，在局域网上能准到微秒。有用，但永远不足以判定两个几乎同时的事件里哪个先发生。",
    "In 1978 Leslie Lamport replaced time by causality. Draw each":
        "1978 年，Leslie Lamport 用因果关系取代了时间。把每个进程画成一条线，它的事件按顺序画成线上的点，消息画成箭头。<bookmark mark='a'/>如果 a 在同一个进程上比 b 早，或者 a 发出"
        "了一条被 b 接收的消息，或者从 a 到 b 有一串这样的步骤，就说事件 a 先于事件 b 发生。<bookmark mark='b'/>如果两者谁都不先于谁，它们就是并发的：它们之间不可能传递过任何信息，所以没有哪个观"
        "察者能说出谁先谁后，而这也无关紧要。先于关系（happened-before）是一个偏序，也是分布式系统唯一能知道的顺序。",
    "Lamport's clocks turn the partial order into numbers.":
        "Lamport 时钟把这个偏序变成数。<bookmark mark='a'/>每个进程维护一个计数器，每发生一个事件就加一。每条消息都带着发送者的计数器，而接收者会跳过它：取自己的和消息里的两者中较大的那个，再加一。"
        "<bookmark mark='b'/>于是，如果 a 先于 b 发生，a 的数就更小。数相等时按进程编号打破平局，结果就是一个所有进程都认同、并且与因果一致的全序，这足以在没有中央服务器的情况下搭建一把互斥锁。"
        "<bookmark mark='c'/>但反过来不成立。在我们检查的二百次随机执行里，并发的事件对几乎每次都得到不同的数，二万三千对里有一万九千对，所以数更小并不意味着更早。",
    "To capture causality exactly, each process keeps not one":
        "要精确地捕捉因果关系，每个进程维护的不是一个计数器，而是一个向量，每个进程占一项：它听说过每个进程的多少个事件。这就是 Colin Fidge 和 Friedemann Mattern 在 1988 年提出的向量时钟。"
        "<bookmark mark='a'/>进程在每个事件上把自己那一项加一，收到消息时，与消息携带的向量逐项取最大值。<bookmark mark='b'/>现在，a 先于 b 发生，当且仅当 a 的向量在每一项上都小于或"
        "等于 b 的，并且至少有一项更小。证明是这样的：a 的向量里属于它自己进程的那一项，记录的是 a 的位置，而 b 的向量要达到这个计数，只能是某条消息链把它带了过去。<bookmark mark='c'/>我们在二百次随"
        "机执行、四万二千对事件上检验了这条定理：每一次都精确无误。第33部分的数据竞争检测器用的正是这个，只是把进程换成了线程。",
    # ------------------------------------------------------------------ s04_snapshot
    "Chapter three. Snapshots.":
        "第三章。快照。",
    "A snapshot records each process's state, but the processes":
        "快照记录每个进程的状态，但这些进程无法在同一瞬间全部停下，因为根本不存在这样一个瞬间。所以快照是穿过时空图的一道割：在每个进程的线上取一个点。<bookmark mark='a'/>如果每一条在割之前被接收的消息，也都是"
        "在割之前被发送的，这道割就是一致割。这样的割是系统可能处于过的一个状态，即使它从未在任何一个真实时刻处于这个状态。<bookmark mark='b'/>这里，红色的割记录了一条到达 P 一的消息，而在图中，P 零还没有"
        "发送它。钱凭空出现了，或者一把锁同时被两个进程持有。这道割描述的是一个绝不可能发生过的状态。",
    "K. Mani Chandy and Leslie Lamport found how to take a":
        "K. Mani Chandy 和 Leslie Lamport 在 1985 年找到了在系统持续运行时取得一致割的方法。<bookmark mark='a'/>发起快照的进程记录自己的状态，并在它的每一条出信道上发送一条"
        "特殊的消息：标记。<bookmark mark='b'/>一个进程收到它的第一个标记时，记录下自己此刻的状态，把那条信道记为空，并在自己的所有信道上发送标记。<bookmark mark='c'/>在其余每一条入信道上，"
        "它记录到达的一切，直到那条信道的标记到来：这些消息当时正在穿越这道割的途中。<bookmark mark='d'/>它之所以行得通，是因为信道是先进先出的：标记把发送者记录状态之前发出的一切，与之后发出的一切分隔开来。",
    "We gave four processes a thousand units of money and let":
        "我们给四个进程一千单位的钱，让它们通过延迟随机的信道互相发送随机数额，永不停止。然后，进程零发起了一次快照。<bookmark mark='a'/>记录下的余额加起来是七百四十八，五条信道上被截在途中的钱是二百五十二：恰"
        "好一千。<bookmark mark='b'/>一次天真的普查，挨个询问每个进程的余额，每问一个隔一秒，得到的是七百四十七：在途的钱漏掉了，还有一些被算了两次。在五十次运行里，每次快照都精确无误，而每次普查都是错的。"
        "<bookmark mark='c'/>同一个算法为第46部分的流处理器做检查点，还能检测出一个分布式计算何时陷入了死锁，或者已经结束。",
    # ------------------------------------------------------------------ s05_models
    "Chapter four. Models and consensus.":
        "第四章。模型与共识。",
    "Every result in this part depends on two choices of model.":
        "这一部分的每个结果，都取决于对模型的两个选择。第一个是机器可能怎样失效。<bookmark mark='a'/>崩溃：机器停下来，再也不发任何消息。<bookmark mark='b'/>崩溃恢复：它停下来，然后带着磁盘"
        "上保存的一切重新启动，这正是 Raft 所针对的模型。<bookmark mark='c'/>遗漏：它的一些消息消失了。<bookmark mark='d'/>还有拜占庭失效，以 Lamport 的将军们命名：机器可能做"
        "出任何事，包括对不同的听者说不同的谎。一个程序错误、内存里一个翻转的比特、一个怀有敌意的运维者，看起来都是这样。",
    "The second choice is how time behaves. <bookmark mark='a'/>":
        "第二个选择，是时间怎样表现。<bookmark mark='a'/>在同步系统里，一条消息要多久、一台机器能有多慢，都有已知的上限。所以消息没到，就说明有机器崩溃了。在异步系统里没有上限，一台慢机器看起来和死机器一模一样。部分同步介于两者之间：上限是有的，但你不知道是多少，或者要到某个未知的时刻才开始成立。状态好的时候，互联网就是这样。<bookmark mark='b'/>在实践中，时间问题最后都落在故障检测器上：它会说，我觉得那台机器死了，而它可能说错。Tushar Chandra 和 Sam Toueg 找到了仍能让大家达成一致的最弱的检测器。它只需要做到一点：最终不再怀疑某一台正常的机器。",
    "Now the problem itself. Each process proposes a value, and":
        "现在来看问题本身。每个进程提议一个值，每个正确的进程最终都必须决定其中一个。<bookmark mark='a'/>一致性：没有两个正确的进程做出不同的决定。<bookmark mark='b'/>有效性：决定的值是某个"
        "提议之一，所以那个平凡的协议，总是决定零，就被排除了。<bookmark mark='c'/>终止性：每个正确的进程确实都会做出决定。<bookmark mark='d'/>对一个值解决了这个问题，你就能对一个序列解决它"
        "：日志里的下一条、下一位领导者、一个事务是否提交、谁持有一把锁。共识是每个复制系统的核心。",
    "If time is kept, consensus is easy, given enough rounds.":
        "如果时间有保障，只要轮数足够，共识就很容易。<bookmark mark='a'/>在 FloodSet 里，每一轮，每个进程都把它见过的每个值发给所有人，最后一轮结束后，每个进程决定它见过的最小值。难点在于一轮进行到一"
        "半时发生的崩溃：一些进程收到了那台垂死机器的消息，另一些没有。<bookmark mark='b'/>我们检查了每一种崩溃模式：谁崩溃，在哪一轮，以及到底哪些消息先发了出去。允许 f 次崩溃时，f 轮总存在反例，而 f "
        "加一轮从来没有。<bookmark mark='c'/>这是最简单的一个：三个进程，一轮。进程零持有唯一的零，它在消息送达进程一、但还没送达进程二时崩溃了。进程一决定零，进程二决定一。",
    "Both halves are provable. <bookmark mark='a'/> Sufficiency":
        "两半都可以证明。<bookmark mark='a'/>先看充分性。在 f 加一轮里至多发生 f 次崩溃，所以总有某一轮完全没有崩溃。在这干净的一轮里，每个活着的进程都把自己的整个集合发给其他每一个进程，所以此后所有活着"
        "的集合都相等，而之后的各轮会让它们保持相等：每个人看到的是同一个最小值。<bookmark mark='b'/>必要性由 Michael Fischer 和 Nancy Lynch，以及 Danny Dolev 和 Ra"
        "y Strong 证明。对付任何在 f 轮内做出决定的协议，每一轮让一个进程崩溃，每个都恰好在只告诉了另一个进程之后崩溃。这样就构造出一条执行链，链上每一个执行，在某个正确进程看来都与下一个无法区分，从所有输入都是零一直"
        "延伸到所有输入都是一，而沿着这条链，必然有某两个相邻的执行做出不同的决定。<bookmark mark='c'/>所以，即使时钟完美，容忍 f 次崩溃也要付出 f 加一轮消息的代价。而没有时钟，情况要糟得多。",
    # ------------------------------------------------------------------ s06_flp
    "Chapter five. FLP.":
        "第五章。FLP。",
    "The proof of Fischer, Lynch and Paterson rests on one idea.":
        "Fischer、Lynch 和 Paterson 的证明建立在一个想法之上。<bookmark mark='a'/>一个格局是对一切的快照：每个进程的状态，以及每一条在途的消息。"
        "<bookmark mark='b'/>如果这次运行无论怎样继续下去，最后都判定为零，就称它是零价的；如果无论怎样都判定为一，就是一价的；如果两种结果都还有可能，就是二价的。"
        "<bookmark mark='c'/>一个正确的协议，必然会在某一步从二价走到单价：那一步，才是真正做出决定的地方。这个定理表明，一个只控制消息投递顺序、并且可以让一个进程崩溃的对手，总能避开那一步。",
    "We can watch the dilemma on tiny protocols. Three processes,":
        "我们可以在很小的协议上看清这个两难。三个进程，各持一个比特；其中一个可能崩溃。每个进程把自己的比特发给其他进程，而我们的探索器尝试每一种投递顺序和每一种崩溃。<bookmark mark='a'/>第"
        "一个协议等待两个值，因为它不能去等一个可能已经崩溃的进程，然后按多数做决定，平局时取零。有三种输入模式是二价的，在每一种里，都有某个调度让两个进程做出不同的决定：一个听到的是零和一，另一个听到的是一和"
        "一。<bookmark mark='b'/>第二个协议等待全部三个值。它从不出现分歧，但只要有一个进程崩溃，其他进程就会永远等下去。<bookmark mark='c'/>等得太少，你可能会错；等所有"
        "人，你可能会卡住。FLP 说，每一个确定性协议，无论多么巧妙，都会落进这两个坑中的一个。",
    "The proof has two lemmas. <bookmark mark='a'/> The first":
        "这个证明有两个引理。<bookmark mark='a'/>第一个说，某个初始格局是二价的。把输入从全零到全一排成一列，每次只改变一个进程的输入。第一个是零价的，最后一个是一价的，所以中间某处有两个相"
        "邻的格局，价不相同。它们只在一个进程的输入上有差别，而如果那个进程在一开始就崩溃，谁也分辨不出它们，所以它们终究不可能有相反的价：其中一个必定是二价的。我们在表里看到过三个这样的格局。"
        "<bookmark mark='b'/>第二个引理说，从一个二价格局出发，无论哪条消息在等待投递，对手都可以投递它，并且仍然落在某个二价格局上。否则就会存在一个关键步，而分情况讨论表明，不同进程上的步"
        "骤可以交换次序，同一进程上的步骤则可以通过让那个进程崩溃而被掩盖。<bookmark mark='c'/>现在从二价出发，一直投递最老的那条消息，每次都保持二价。每条消息最终都会到达；没有谁被永远噤声"
        "；而也没有谁会做出决定。",
    "FLP is about guarantees, and there are three ways to weaken":
        "FLP 讲的是保证，而削弱保证的方式有三种。<bookmark mark='a'/>放弃确定性：抛硬币。对手控制调度，却无法预测硬币，Michael Ben-Or 1983 年的协议以概率一终止。"
        "<bookmark mark='b'/>放弃纯粹的异步：假设网络最终会守规矩，并且守得足够久。Dwork、Lynch 和 Stockmeyer 证明了，这样一来，协议就能始终安全，并且只要网络守规矩，"
        "就能保持活性。<bookmark mark='c'/>或者加一个预言机：故障检测器，在实践中就是一个有时会出错的超时。<bookmark mark='d'/>谁也得不到的，是一个始终安全、又始终有活性"
        "的确定性协议。Paxos 和 Raft 做出了选择：安全性永远保证，活性只在网络良好时保证。这正是那五台 Pebble 所放弃的。",
    "Here is Ben-Or's protocol at work. <bookmark mark='a'/> In":
        "来看 Ben-Or 的协议怎样运行。<bookmark mark='a'/>在每个阶段，每个进程都说出自己手里的值。如果多数进程说的一样，这个值就被提议。如果提议它的进程超过 f 个，就定下来。只要看到一个提议，你就改用它。一个提议都没看到，就抛硬币。等到碰巧有足够多的硬币一致，下一个阶段就能决定。<bookmark mark='b'/>我们把它运行了两千次：五个进程，其中两个崩溃，消息随机延迟。平均用了四轮，四分之三的运行在五轮以内结束，最长的一次用了二十七轮。<bookmark mark='c'/>它从来没有出现分歧，也每次都结束了。但没有人能说出一个永远够用的轮数，这正是 FLP 所说的。",
    # ------------------------------------------------------------------ s07_paxos
    "Chapter six. Paxos.":
        "第六章。Paxos。",
    "Leslie Lamport wrote Paxos up in 1989 as the legislature of":
        "Leslie Lamport 在 1989 年写下了 Paxos，把它写成一个虚构希腊岛屿上的议会，这个寓言令人如此费解，以至于论文等了九年才得以发表。这里我们直白地讲。一些进程提议值，一组接受者投票"
        "，这里是五个。<bookmark mark='a'/>在第一阶段，提议者选一个比它用过的任何编号都大的选票编号，请求每个接受者做准备。<bookmark mark='b'/>每个还没有对更高选票做出承"
        "诺的接受者，就承诺从此忽略更低的选票，并报告它已经接受过的、编号最高的提议，如果有的话。<bookmark mark='c'/>拿到多数派的承诺后，提议者进入第二阶段。它必须提议报告给它的最高选票的那"
        "个值；只有在没有任何报告时，才可以提议它自己的值。<bookmark mark='d'/>接受者会接受，除非它在此期间已经承诺了更高的选票；而一旦多数派在同一张选票中接受了某个值，这个值就在那一刻被选定。",
    "Safety is a short induction. <bookmark mark='a'/> Suppose v":
        "安全性是一个简短的归纳。<bookmark mark='a'/>假设 v 在选票 b 中被选定。我们证明，每个选票更大的接受请求都携带 v。<bookmark mark='b'/>取这样一张选票，b "
        "撇。它的提议者从某个多数派那里收集了承诺，而在选票 b 中接受了 v 的那个多数派与它有重叠，因为五个接受者中的任意两个多数派，至少共享一个成员。<bookmark mark='c'/>那个共享的接受"
        "者报告说，它在选票 b 或更晚的选票中接受过某个值，所以报告给提议者的最高选票位于 b 和 b 撇之间，而由归纳假设，它的值就是 v。提议者被迫提议 v。<bookmark mark='d'/>所以无"
        "论之后发生什么，无论消息怎样延迟，都不可能再有别的值被选定。这个证明完全不用任何时间假设；所有的工作，都由多数派的交集完成。",
    "Paxos is always safe, but it need not make progress.":
        "Paxos 始终安全，但它不一定能取得进展。<bookmark mark='a'/>两个提议者可能会决斗：A 准备选票一，B 在 A 的接受请求到达之前准备了选票二，于是 A 的接受请求被拒绝；A 再"
        "准备选票三，这又让 B 的接受请求被拒绝；如此往复。我们把它运行了四百次，提议者有一到四个，丢包率百分之五，而且提议者一被拒绝就立即重试。有四个提议者时，选定一个值平均要三十四张选票。如果重试前随机停"
        "顿一下，大约四张。<bookmark mark='b'/>每次运行中安全性都成立；受损的只有进展，这正是 FLP 留下的那份自由。<bookmark mark='c'/>真正的解药是选出一个特殊的提议"
        "者，也就是领导者，而选举领导者需要超时，所以它依赖于网络最终守规矩。",
    "One decision is not a system. Multi-Paxos runs one instance":
        "一个决定还不是一个系统。Multi-Paxos 为日志的每个槽位运行一个实例。<bookmark mark='a'/>一个稳定的领导者只运行一次第一阶段，一次性覆盖未来所有的槽位，从那以后，每条命令只"
        "需要到多数派的一次往返。<bookmark mark='b'/>Google 在此基础上构建了它的 Chubby 锁服务，后来又构建了 Spanner。Brian Oki 和 Barbara Lisk"
        "ov 1988 年的视图戳复制，本质上是同一个协议，是独立发现的。<bookmark mark='c'/>但构建 Chubby 的工程师们写道，论文与一个能运行的系统之间，差距是巨大的：磁盘损坏、租约"
        "、快照、更换机器集合，全都留作了习题。Raft 正是为了弥合这道鸿沟而设计的。",
    # ------------------------------------------------------------------ s08_raft
    "Chapter seven. Raft.":
        "第七章。Raft。",
    "Diego Ongaro and John Ousterhout designed Raft in 2014 with":
        "Diego Ongaro 和 John Ousterhout 在 2014 年设计了 Raft，目标只有一个，而且明明白白：要让人看得懂。它把共识分解为领导者选举、日志复制和安全性。"
        "<bookmark mark='a'/>每台服务器要么是追随者，要么是候选者，要么是领导者。一个追随者如果一段时间都没有收到领导者的消息，就会超时，成为候选者；一个候选者如果拿到多数派的选票，就成为领"
        "导者；任何人只要看到来自更高任期的消息，就退回追随者。<bookmark mark='b'/>时间被切分成编了号的任期，每个任期最多一个领导者，每条消息都携带发送方的任期，它扮演的正是 Paxos 中"
        "选票的角色。<bookmark mark='c'/>在一项针对斯坦福和伯克利学生的研究中，Raft 确实比 Paxos 更容易学。",
    "An election. <bookmark mark='a'/> The candidate increments":
        "一次选举。<bookmark mark='a'/>候选者把任期加一，给自己投票，然后向其他所有人请求选票。每台服务器每个任期只投一票，投给第一个来请求的候选者，而且只有当那个候选者的日志至少和自己的一"
        "样新时才投；我们会看到这是为什么。<bookmark mark='b'/>如果两台服务器在同一时刻超时，它们就会分掉选票，谁也赢不了，然后又一起超时：这就是 FLP 那种无休止的犹豫不决，出现在了实践"
        "中。Raft 的补救办法是把超时随机化。<bookmark mark='c'/>我们让五台服务器中的领导者崩溃了三百次，并给选举计时。超时完全相同时，从来没有选出过领导者，连一开始都没有。加上百分之二"
        "的随机性，大多数运行也从未选出领导者，其余的需要十个任期。超时分布在两倍的范围内，正如论文所推荐的，新的领导者只用了一个任期，不到两百毫秒。",
    "Once elected, the leader takes commands from clients,":
        "领导者一旦当选，就从客户端接收命令，把它们追加到自己的日志里，再发送给追随者。这里的每个方块是一个日志条目，标着创建它的领导者所在的任期。<bookmark mark='a'/>每条 AppendEn"
        "tries 消息携带新的条目，以及紧挨在它们之前那个条目的索引和任期。追随者的日志里如果没有那个条目，就会拒绝，领导者就后退一个条目再试，直到找到双方一致的位置；然后追随者丢弃那个位置之后的所有内容，"
        "接收领导者的条目。<bookmark mark='b'/>这就给出了日志匹配性质：如果两份日志在相同的索引上有任期相同的条目，那么到那个位置为止，它们完全相同；这由归纳可得，因为每一次追加都检查了它的"
        "前一个条目。<bookmark mark='c'/>这里的第三个追随者持有两个来自任期二的条目，一个被废黜的领导者始终没能提交它们。它们将被覆盖。",
    "When is an entry safe? <bookmark mark='a'/> An entry is":
        "一个条目什么时候是安全的？<bookmark mark='a'/>一旦创建它的领导者把它存到了多数派服务器上，这个条目就被提交了，而已提交的条目会按顺序应用到每台服务器的状态机上。"
        "<bookmark mark='b'/>提交必须在领导者更替之后依然有效。这正是投票限制的任务：服务器只投票给日志至少和自己一样新的候选者，而既然获胜者需要多数派的选票，这个条目又在多数派上，那么必有"
        "某个投票者持有它，所以获胜者也必定持有它。每个已提交的条目，都在之后每一个领导者的日志中。<bookmark mark='c'/>还有一个微妙的陷阱，就是论文中的图八。领导者不能仅仅靠数副本数，来提交"
        "一个来自更早任期的条目：这样的条目可能已经位于多数派上，却仍然会被之后的领导者覆盖。它只能间接地提交旧条目，办法是在它们之后提交一条自己任期的条目。<bookmark mark='d'/>我们在自己的"
        " Raft 里恰好埋下了这个漏洞。在一千个随机故障调度中，它只暴露了一次：一个之后的领导者，缺少一个已经提交的条目。这个漏洞是真实存在的，而随机测试几乎找不到它。",
    # ------------------------------------------------------------------ s09_ourraft
    "Chapter eight. Our Raft, attacked.":
        "第八章。我们的 Raft，遭受攻击。",
    "Our Raft is about three hundred lines of Python, following":
        "我们的 Raft 大约有三百行 Python，遵循的是论文里那一页的规则摘要。正确性不是读一读代码就能看出来的，所以我们在每一个事件之后，都检查论文所证明的四条性质。"
        "<bookmark mark='a'/>选举安全：每个任期最多一个领导者。<bookmark mark='b'/>日志匹配。<bookmark mark='c'/>领导者完整性：已提交的条目，在之后每"
        "一个领导者的日志中。<bookmark mark='d'/>还有用户真正关心的那一条：任何两台服务器，都不会在同一位置上应用不同的命令。<bookmark mark='e'/>服务器在崩溃后保留它们的"
        "任期、选票和日志，就像存在磁盘上一样，其余的全部忘掉；消息会被延迟，每十条丢一条，还会被分区切断。",
    "Here is the storm from the opening again, now as each":
        "这又是开头的那场风暴，现在画的是每台服务器的提交索引：它知道已经提交的日志条目有多少。<bookmark mark='a'/>天气平静时，五条线一起攀升，彼此只差几毫秒。领导者崩溃时，它的线掉到零，因"
        "为提交索引并不存到磁盘上，其他服务器则停顿五分之一秒，选出新的领导者，继续攀升。<bookmark mark='b'/>在分区期间，每条线都是平的。有旧领导者的那一侧只有两台服务器，另一侧三台里只有两"
        "台活着，所以哪一侧都没有五台中的多数派。Raft 选择一致性而不是可用性，正如第39部分的 CAP 定理所说，总有一样必须让步。<bookmark mark='c'/>网络恢复后，重启的服务器从新领导"
        "者那里重新学到一切，不到一秒，五条线又重新汇合在一起。",
    "We ran a thousand six-second storms against correct Raft and":
        "我们针对正确的 Raft，以及三个各破坏了一条规则的版本，运行了一千场、每场六秒的风暴。<bookmark mark='a'/>正确的 Raft：无论是随机故障还是有针对性的故障，没有任何一次运行出现"
        "违规。<bookmark mark='b'/>一个靠数副本数来提交更早任期条目的版本，也就是图八的陷阱：一千次中出错一次。<bookmark mark='c'/>一个投票者跳过“日志是否够新”检查的版"
        "本：一千次中出错八百七十七次，到处丢失已提交的条目。<bookmark mark='d'/>一个重启时会忘记自己选票的版本，因此能在一个任期里投两次票：随机故障从来没抓到它。但只要瞄准一个故障，在投票"
        "者投票之后的那一瞬间让它崩溃，就有八十七次运行在同一个任期里选出了两个领导者。<bookmark mark='e'/>测试分布式系统是一个搜索问题，往哪里找，比找多久更重要。",
    "What is the log for? Fred Schneider's state machine":
        "日志是用来做什么的？Fred Schneider 1990 年的状态机方法。<bookmark mark='a'/>如果每个副本都从相同的状态出发，按相同的顺序应用相同的确定性命令，那么每个副本最终都"
        "处于相同的状态。共识提供的，就是这个顺序。任何服务，锁服务器、键值存储、配置数据库，都可以这样做到容错。<bookmark mark='b'/>这些命令必须真正是确定性的：不读时钟，不用随机数，甚至不"
        "能遍历一个顺序取决于随机种子的哈希表，而第17部分的表正是这样。etcd、ZooKeeper 和 Consul 正是这样的系统，而 Kubernetes 把它的全部状态都存放在 etcd 里。",
    "One more trap: reads. <bookmark mark='a'/> A leader might":
        "还有一个陷阱：读。<bookmark mark='a'/>领导者也许会根据自己的状态来回答一次读请求，但它可能已经被废黜而不自知：被分区切断，而另一侧的新领导者正在提交写入。它的回答就会是过时的。"
        "<bookmark mark='b'/>为了做到可线性化，领导者要先确认自己仍是领导者，向多数派发一轮心跳；或者像写入一样，让读请求经过日志。<bookmark mark='c'/>或者它持有一份租约"
        "：追随者承诺在一段时间内不选举任何别人，于是领导者在租约到期之前，可以独自回答。这是用一个关于时钟的假设，换掉了一次往返。<bookmark mark='d'/>租约为十秒，时钟漂移为百万分之一百，余"
        "量就必须超过两毫秒，这很容易做到；但一个因为漫长的垃圾回收而停顿的进程，就像第15部分那样，可以活过任何租约，醒来时还以为自己仍是领导者。",
# ------------------------------------------------------------------ s10_byzantine
"Chapter nine. Byzantine generals.":
    "第九章。拜占庭将军。",
"In 1982 Lamport, Robert Shostak and Marshall Pease asked":
    "1982 年，Lamport、Robert Shostak 和 Marshall Pease 提出了一个问题：如果出故障的机器会说谎，会发生什么？他们把它讲成拜占庭将军的故事：一位指挥官向各位副将发出"
    "命令，进攻或撤退，副将们再互相转告自己听到了什么。忠诚的副将必须达成一致，而如果指挥官是忠诚的，他们就必须服从它的命令。<bookmark mark='a'/>三位将军、一个叛徒，这是不可能的。在左边"
    "，指挥官是忠诚的，下令进攻，但叛徒副将一号告诉副将二号：指挥官说的是撤退。<bookmark mark='b'/>在右边，指挥官是叛徒：它命令副将一号撤退，命令副将二号进攻，而忠诚的副将一号如实转告："
    "他说的是撤退。<bookmark mark='c'/>副将二号在两个世界里收到的消息一模一样，所以它在两个世界里必须做同样的事。在左边，它必须进攻，以服从忠诚的指挥官，所以在右边它也进攻。现在对副将一"
    "号用同样的论证，把右边的世界和另一个世界相比：在那里，指挥官忠诚地下令撤退，而说谎的是副将二号。于是副将一号必须撤退。在右边，两位忠诚的副将意见不一。",
"With more generals it works. <bookmark mark='a'/> In the":
    "将军多一些，就行得通了。<bookmark mark='a'/>在口头消息算法，也就是 OM m 中，指挥官发出它的值，然后每位副将各自充当指挥官，递归地运行 OM m 减一，把自己听到的告诉其他人；"
    "每位副将按多数作出决定。<bookmark mark='b'/>我们穷举地检验了它，让叛徒发出的每一条消息都取零或一，遍历所有组合。三位将军、一个叛徒：失败，正如论证所说。四位将军、一个叛徒，无论叛徒"
    "在哪里：总是一致。四位将军、两个叛徒：失败。七位将军、两个叛徒、两轮：总是一致，在我们试过的每一种策略下都是如此。",
"The bound is exact. <bookmark mark='a'/> Necessary: if three":
    "这个界是精确的。<bookmark mark='a'/>必要性：如果三 f 位或更少的将军就能容忍 f 个叛徒，那就把他们分成三组，每组至多 f 位，让三位将军各自模拟一整组。这样就解决了有一个叛徒的"
    "三将军问题，而我们刚刚证明了它不可能。<bookmark mark='b'/>充分性：只要至少有三 f 加一位将军，OM f 就行得通，尽管它的消息数按 n 的 f 加一次方增长。"
    "<bookmark mark='c'/>签名改变了一切：叛徒无法伪造指挥官签过名的东西，有了第30部分的数字签名，无论有多少叛徒，都能达成一致。<bookmark mark='d'/>在异步网络中，三"
    " f 加一这个界对每一个拜占庭协议都成立。要挺过一个说谎者，你需要四台机器；要挺过两个，需要七台。",
"Here is PBFT deciding one request, with four replicas, one":
    "这是 PBFT 决定一个请求的过程，一共四个副本，其中一个出了故障，一声不吭。<bookmark mark='a'/>客户端把请求发给主节点。<bookmark mark='b'/>主节点给它分配一个"
    "序号，并向每个备份副本发送预准备消息。<bookmark mark='c'/>每个接受了它的备份副本，都向其他所有副本广播一条准备消息。一个副本如果持有预准备消息，以及来自二 f 加一个副本、其中包括"
    "它自己的匹配的准备消息，就知道没有哪个忠诚的副本能用这个序号准备另一个请求。<bookmark mark='d'/>接着每个副本都广播提交，一旦收到二 f 加一条提交，就执行这个请求。这第二轮全体对全"
    "体的通信，让这个顺序在更换主节点之后依然保得住。<bookmark mark='e'/>每个副本都发出回复，客户端等待 f 加一个相同的答复，其中至少有一个来自忠诚的副本。出故障的副本三什么也没说，而"
    "什么也没有丢失。",
"Practical Byzantine protocols came much later. <bookmark":
    "实用的拜占庭协议出现得晚得多。<bookmark mark='a'/>Miguel Castro 和 Barbara Liskov 的 PBFT，在 1999 年运行了一个文件系统，它能容忍说谎的副本"
    "，速度却几乎和不做复制的文件系统一样快。一个主节点为请求排序，每个请求都要经过三个阶段：预准备、准备和提交，每个阶段都要等待二 f 加一条匹配的签名消息，这样任意两个这样的法定人数都共享一个忠诚的副本"
    "。如果主节点行为不端，视图切换就会把它换掉。每个副本都和其他每个副本交谈，所以消息数按 n 的平方增长。<bookmark mark='b'/>HotStuff 在 2019 年提出，它只把投票发给领"
    "导者，由领导者把它们合并成单个门限签名：每个阶段的消息数是线性的。对一百个副本来说，OM 需要十的六十六次方条消息，PBFT 大约两万条，HotStuff 六百条。",
# ------------------------------------------------------------------ s11_nakamoto
"Chapter ten. Nakamoto consensus.":
    "第十章。Nakamoto 共识。",
"Every protocol so far assumes we know who the participants":
    "到目前为止的每一个协议，都假定我们知道参与者是谁。拜占庭一致至少需要三 f 加一个参与者，这就预设了可以清点人数。<bookmark mark='a'/>在一个任何人都能加入的开放网络上，一个攻击者可"
    "以假装成一百万个参与者。2008 年，化名 Satoshi Nakamoto 的人用计算取代了身份。<bookmark mark='b'/>一个装着交易的区块，只有当它的哈希值，也就是第29部分的 S"
    "HA-256，落在某个目标值以下时才算数，而要找到这样的区块，平均需要固定数量的猜测。投票按计算能力加权，而计算能力是无法伪造的。<bookmark mark='c'/>每个区块都指明它的前一个区块，"
    "每个人都去延长背后工作量最多的那条链。两个矿工可能同时找到区块，让链分叉，但其中一边很快就会领先。一笔付款之上又建起 z 个区块之后，商家才信任这笔付款。",
"How safe is a payment with z confirmations? <bookmark":
    "一笔有 z 个确认的付款有多安全？<bookmark mark='a'/>一个拥有计算能力份额 q 的攻击者，秘密地挖一条对手链，其中略去这笔付款，并竞速去超过诚实的链。每找到一个区块，它属于攻击者的"
    "概率是 q，这是一个对攻击者不利的有偏随机游走；从落后 k 个区块的位置出发，它最终追上的概率是 q 比 p 的 k 次方。<bookmark mark='b'/>Nakamoto 的论文用泊松近似计"
    "算了这个风险。精确的答案由 Meni Rosenfeld 在 2014 年算出，用的是负二项分布，而我们二十万次模拟的竞速吻合的是精确答案，而不是论文：对于一个百分之十的攻击者和六个确认，风险不是百分"
    "之零点零二，而是百分之零点零六。<bookmark mark='c'/>要把风险降到千分之一，面对百分之十的攻击者需要六个区块，面对百分之三十需要三十二个，面对百分之四十需要一百三十三个。这里的安全是"
    "概率性的，它随着等待呈指数衰减。",
"Bitcoin's security argument assumed that a miner's best":
    "Bitcoin 的安全论证假定，矿工的最佳策略就是遵守规则。2014 年，Ittay Eyal 和 Emin Gün Sirer 证明了事实并非如此。<bookmark mark='a'/>一个自私的"
    "矿池把自己找到的区块秘而不宣，只在要推翻诚实矿工找到的区块时才发布它们，于是诚实的工作就白费了。<bookmark mark='b'/>我们在每一种矿池规模下都模拟了二十万个区块，结果都落在他们的公式"
    "上。<bookmark mark='c'/>在虚线上，收益等于算力，也就是公平的份额。一旦自私矿池拥有三分之一的算力，它就会升到这条线之上；如果在平局时有一半诚实矿工站在它的区块一边，那么四分之一就够"
    "了。<bookmark mark='d'/>诚实的多数是不够的。在开放系统中，激励本身就是协议的一部分。",
"Open membership has a price. <bookmark mark='a'/> Bitcoin":
    "开放的成员资格是有代价的。<bookmark mark='a'/>Bitcoin 每秒大约结算七笔交易，每十分钟一个区块，而它的矿工消耗的电力相当于一个中等国家的规模：这就是用计算来投票的代价。<bo"
    "okmark mark='b'/>权益证明则按存入的货币来给投票加权，一个验证者如果被抓到签署相互冲突的区块，这笔押金就会被罚没。Ethereum 在 2022 年完成了转换，把能耗削减了百分之九十九"
    "点九以上。<bookmark mark='c'/>在底层，权益证明的链在它们的验证者之间运行一个拜占庭一致协议，于是三 f 加一这个界又回来了，只不过按币来计数，而不是按机器。"
    "<bookmark mark='d'/>剩下的区别是终局性：Nakamoto 的链永远只是很可能已经终局，等得越久，可能性越大；而一个 BFT 决定，在法定人数签名的那一刻就是终局的。",
# ------------------------------------------------------------------ s12_frontier
"Chapter eleven. Frontier: proving and breaking.":
    "第十一章。前沿：证明与破坏。",
"How does anyone know a distributed system is correct? There":
    "人们怎么知道一个分布式系统是正确的？有三种答案，而这个领域三种都在用。<bookmark mark='a'/>检验一个模型。Amazon 的工程师们用 Lamport 的 TLA+ 为 S3、Dyna"
    "moDB 和其他系统写了规约，模型检验器找出了设计评审和测试都漏掉的缺陷，其中一个需要一串精确的三十五步才会出现。<bookmark mark='b'/>测试真实的系统。Kyle Kingsbury "
    "的 Jepsen 给真实的数据库制造网络分区，并对照可线性化，也就是第33部分的那个性质，来检查历史记录；它在一长串系统中找到了丢失的写入和过时的读取，而这些系统的文档承诺的却是另一回事。<bookm"
    "ark mark='c'/>或者证明实现本身。2015 年，用 Coq 写的 Verdi 项目和用 Dafny 写的 IronFleet，验证了 Raft 和 Paxos 的可运行实现，代价是每一行代"
    "码都要配上好几行证明。<bookmark mark='d'/>我们自己的测试战役说明了为什么前两种方法很难：图八的那个缺陷在一千场随机风暴中只出现了一次，而遗忘投票的缺陷一次也没出现，直到一个瞄得很准"
    "的故障在八十七次运行中把它暴露了出来。",
"Fifty years of lower bounds say what agreement must cost.":
    "五十年来的下界，说明了达成一致必须付出什么代价。<bookmark mark='a'/>有时钟的崩溃故障：f 加一轮。没有时钟：根本不存在确定性的协议。会说谎的机器：n 至少是三 f 加一，除非消息带"
    "签名。而 Danny Dolev 和 Rüdiger Reischuk 证明了：任何确定性的拜占庭一致协议，在最坏情况下，发送的消息数都必须按 n 的平方增长。直到 2022 年，部分同步下的协议才在"
    "最坏情况下达到了这个界。<bookmark mark='b'/>HotStuff 每个领导者的线性代价只是好的情形：一连串出故障的领导者会让它重新变成平方级，而设计出在一切顺利时便宜、在不顺利时又最优"
    "的协议，是当前的研究课题。",
"Where this leaves the field. <bookmark mark='a'/> Finding":
    "这个领域如今走到了哪里。<bookmark mark='a'/>高效地发现缺陷：哪些故障调度会暴露哪些缺陷？对深层的缺陷，随机搜索毫无希望；更聪明的策略，由覆盖率引导，或者由每个结果依赖于哪些消息来引"
    "导，在实践中有帮助，但还没有任何理论说明需要运行多少次才够。<bookmark mark='b'/>验证真正在运行的东西：证明覆盖的是协议，但真实系统还加上了成员变更、快照，以及会悄无声息地损坏数据的"
    "存储，而证明很少能跟上代码的步伐。<bookmark mark='c'/>拜占庭一致在延迟和消息数上可以达到的最佳组合。<bookmark mark='d'/>还有灰色故障：机器变慢了，或者只让部分请"
    "求失败，它们会击败这一部分里每一个干净的模型。<bookmark mark='e'/>这一部分的研究问题，请你设计一种故障注入策略，用尽可能少的运行次数，找出我们植入 Raft 的全部三个缺陷。",
# ------------------------------------------------------------------ s13_outro
"What we built in this part. The two generals, who cannot be":
    "这一部分我们搭建了什么。两位将军，他们永远无法确定。用因果关系代替时间，有 Lamport 时钟和向量时钟，还有对一个永不停止的系统拍下的快照。在时间有保证的时候，f 加一轮就能达成共识；而 FLP "
    "证明了，在时间没有保证的时候，共识无法得到保证。硬币、故障检测器和部分同步，是绕过它的几条路。Paxos 和 Raft，之所以安全，是因为多数派必然相交；我们的 Raft 挺过了一千场风暴，而它那些坏"
    "掉的孪生兄弟没有。还有叛徒：三 f 加一、PBFT、HotStuff，以及 Nakamoto 的工作量之链。",
"Where this comes back. Part 39 replicates data at scale:":
    "它们会在哪里再出现。第39部分在大规模上复制数据：法定人数、两阶段提交、CAP 定理、Spanner 的原子钟，还有作业本身，在十六台 Pebble 上运行，其中一台会崩溃。第45部分的 Kubern"
    "etes 把它的状态存在 etcd 里，而 etcd 就是 Raft。第46部分的流处理器用 Chandy 和 Lamport 的快照来做检查点。而第54部分会回到 TLA+ 和证明。",
"In practice. Do not write your own consensus: use etcd,":
    "在实践中。不要自己写共识：用 etcd、ZooKeeper 或 Consul 来做领导者选举、锁和配置。运行三个或五个投票者，绝不要四个，因为四个能容忍的故障并不比三个多。让选举超时远远长于一个往返时"
    "间，把它随机化，并当心垃圾回收造成的停顿。给每一把锁配一个隔离令牌，由受保护的资源来检查，否则一个被暂停的持锁者会醒过来，然后写入。还有，用注入的故障来测试，瞄准那些要紧的时刻。",
"Six problems, with full solutions in the part's notes. Pause":
    "六道习题，完整解答在这一部分的笔记里。任何一道都可以暂停来看。第五道是动手题：给我们的 Raft 加上成员变更，这是每个真实部署都需要的部分，并扩展检查器来覆盖它。最后一道标着星号，是研究问题：找到一"
    "种注入故障的方法，能很快暴露我们植入的全部三个缺陷，并论证它也能找到你没有植入的缺陷。",
"Next time, Part 39: Distributed systems, scale. Replication":
    "下一次，第39部分：分布式系统，规模。复制与法定人数，两阶段提交以及它为什么可能永远阻塞，精确表述的 CAP 定理，还有 Spanner，它用原子钟换来了一致性。而作业会在十六台 Pebble 上运行"
    "，其中一台会在中途崩溃：账本第十五行。",
"The books and papers this part follows are on screen and in":
    "这一部分所依据的书和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
