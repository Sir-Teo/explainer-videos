"""Chinese narration for cs40: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第40部分：软件工程"

CHAPTERS = {
    "Hook": "软件危机，以及这个代码库",
    "Parnas": "1. 复杂性，以及 Parnas 的准则",
    "Abstraction": "2. 抽象与契约",
    "Coupling": "3. 耦合，量出来",
    "Design": "4. 设计，大处与小处",
    "Testing": "5. 测试，以及会说谎的测试",
    "Mutation": "6. 测试测试本身",
    "Change": "7. 修改能工作的代码",
    "Process": "8. 评审与流程",
    "People": "9. 团队",
    "Estimation": "10. 估算",
    "Profession": "11. 这门职业",
    "Frontier": "12. 前沿：证据，以及会写代码的机器",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Next time, Part 41: version control, builds and dependencies.":
        "下一次，第41部分：版本控制、构建与依赖。<bookmark mark='a'/>git 原来是一张由内容寻址的对象组成的默克尔图；<bookmark mark='b'/>合并是带着共同祖先的三方比较；<bookmark mark='c'/>构建系统是图上的增量计算；<bookmark mark='d'/>而挑选依赖的版本是 NP 完全的。",
    "You try a new tool, and your work flies. You'd swear it made you twice as fast.":
        "你试了一件新工具，干活飞快。你敢发誓，它让你快了一倍。<bookmark mark='a'/>可也许那活儿本来就简单。也许明天有人要花一整天去修你今天做的东西。<bookmark mark='b'/>一个朋友的说法正好相反。<bookmark mark='c'/>想弄清楚，光靠两个人和他们的感觉可不够。对会写代码的机器来说，也是一样。",
    "A surgeon needs a licence. So does a pilot, and in many countries whoever rewires your house.":
        "外科医生需要执照。飞行员也要，在许多国家，给你家重新布线的人也要。<bookmark mark='a'/>可是手术室里、驾驶舱里的程序呢？在大多数地方，写它的人不需要执照。<bookmark mark='b'/>而它可能造成的伤害同样真实。<bookmark mark='c'/>那么，写程序的人，对依赖这些程序的人负有什么责任？",
    "You tell a friend you'll be there in twenty minutes.":
        "你告诉朋友，二十分钟后到。<bookmark mark='a'/>要是一路绿灯，也许十五分钟就到了。<bookmark mark='b'/>可碰上修路，或者找不到钥匙，那就要一个小时。<bookmark mark='c'/>你可能迟到四十分钟，却绝不可能早到四十分钟。把二十个这样的承诺加在一起，就是一个软件项目。",
    "One person picks the apples in an orchard in ten days. Ten people do it in one.":
        "一个人摘完一座果园的苹果要十天。十个人一天就够了。<bookmark mark='a'/>现在让十个人在明天之前合写一篇短篇小说。<bookmark mark='b'/>每个人都得知道别人在写什么，否则主角第二页死了，第五页又来吃晚饭。<bookmark mark='c'/>一天就在讨论中过去了。程序更像果园，还是更像小说？",
    "There are four jobs to do in the house.":
        "家里有四件活要干。<bookmark mark='a'/>星期一你四件同时开工，好让每件事都有进展。到了星期五，每间屋里都是工具，一件也没干完。<bookmark mark='b'/>你的邻居有同样的四件活，一次只干一件。到星期五，三件干完了。<bookmark mark='c'/>你们俩整个星期都没闲着。邻居知道什么你不知道的事？",
    "Guests in ten minutes! You push everything into the cupboard and shut the door, and the room looks perfect.":
        "客人十分钟后就到！你把所有东西塞进柜子，关上门，房间看起来完美极了。<bookmark mark='a'/>这招管用，下周你又来一次。<bookmark mark='b'/>很快，找一把剪刀要半个小时。<bookmark mark='c'/>那些时间是你借来的，现在要连本带利地还。程序里也有这样一个柜子。什么时候这样做才划算？",
    "A museum has a night guard, and a log that shows the guard walked past every door.":
        "一座博物馆有位夜间保安，还有一份记录，显示保安走过了每一扇门。<bookmark mark='a'/>可他看了吗？记录说不出来。<bookmark mark='b'/>于是一天晚上，馆长故意留了一扇窗没关，什么也没说。<bookmark mark='c'/>如果早上的报告写着一切正常，你就对这位保安有了新的了解。你也可以用同样的办法来测试你的测试。",
    "The smoke alarm goes off while you're making toast. You jump up, and there's no fire.":
        "你在烤面包，烟雾报警器响了。你跳起来一看，并没有着火。<bookmark mark='a'/>星期二它又响了，星期四又响。到了第三周，没有人再站起来。<bookmark mark='b'/>有人把电池取了出来。<bookmark mark='c'/>后来有一天夜里，真的着火了。没事也乱叫的警报会教你不再理它，而测试也会这样。",
    "A cook says to another: start with a roux. One word, and nobody has to explain about the flour and the butter.":
        "一个厨师对另一个说：先做个油面酱。就一个词，谁也不必解释面粉和黄油的事。<bookmark mark='a'/>建筑工说拱，织毛衣的人说麻花针。<bookmark mark='b'/>每门手艺都会给反复出现的答案起名字。<bookmark mark='c'/>可是刚学会一个巧妙新词的新手，总想到处都用。这样的词什么时候有用，什么时候坏事？",
    "You'd like to knock down one wall in an old house.":
        "你想在一座老房子里拆掉一面墙。<bookmark mark='a'/>可墙里有根水管，给楼上的浴室供水。<bookmark mark='b'/>这面墙还撑着一部分屋顶。<bookmark mark='c'/>这些图纸上都没有。等你手里拿着锤子，才会发现。在一个大程序里，你怎么知道有什么靠着你正要改的东西？",
    "You can plug in a lamp without knowing a thing about power stations.":
        "你可以插上一盏台灯，而对发电厂一无所知。<bookmark mark='a'/>插座向你许下了一个承诺：永远是这个形状、这个电压。<bookmark mark='b'/>后来有人卖给你一个转接头。插上去严丝合缝，却给你的台灯送去了两倍的电压。<bookmark mark='c'/>形状对了，承诺却破了。怎样把承诺写下来，才能让机器抓住这种问题？",
    "In one busy kitchen, every cook fetches their own ingredients. One night the store room is rearranged, and the next day nobody can find the salt.":
        "在一间忙碌的厨房里，每个厨师都自己去拿食材。一天夜里，储藏室重新摆放了，第二天谁也找不到盐。<bookmark mark='a'/>隔壁有一个人专管储藏室，厨师们只管开口要。<bookmark mark='b'/>他们的架子也重新摆过，厨师们根本没察觉。<bookmark mark='c'/>差别在于有多少人知道盐放在哪儿。",
    "Industry has picked up ideas from functional programming too.":
        "业界也从函数式编程里学了一些想法。<bookmark mark='a'/>左边是一个订单，有两个标志和一个可有可无的运单号。这就允许八种组合，包括一个既已付款又已取消的订单。右边的类型恰好只有业务允许的四种形态。Yaron Minsky 的建议是让非法状态无法表示，于是一整类错误根本写不出来。<bookmark mark='b'/>Gary Bernhardt 把所有决定放进纯函数，很容易测试，再把输入、输出和时间留在外面薄薄的一层壳里。<bookmark mark='c'/>而一个永不改变的值，可以放心地在线程之间共享，也可以放心地缓存。",
    "How often should your work join everyone else's?":
        "你的工作该多久和大家的合到一起？<bookmark mark='a'/>我们模拟了十个人修改四百个文件，其中几个特别热门，每人每天改六次。每个人都在分支上工作，隔一段固定的时间合并回来。两个分支改了同一个文件的同一处，就是冲突。<bookmark mark='b'/>每小时合并一次，几乎没有冲突。每天一次，三分之一的合并有冲突，不严重。每周一次，几乎次次冲突，要理清十一处。而且等待并不省事：每天合并，一周有三次冲突，两周一次的分支则有十五次。<bookmark mark='c'/>这就是持续集成的理由：每天至少并入主线一次，每次合并都跑测试。",
    "In 1994 four authors made a catalogue of design patterns: answers that keep coming back, each with a name.":
        "1994年，四位作者编了一本设计模式的目录：反复出现的答案，每个都有名字。<bookmark mark='a'/>其中许多你已经见过。策略模式在同一个接口后面把一种算法换成另一种。观察者模式通知所有登记过的人：有变化了。访问者模式走遍一棵固定的类型树。适配器负责包装，装饰器负责扩展，工厂负责挑选。<bookmark mark='b'/>许多模式之所以存在，是因为1994年的语言缺了点什么。Peter Norvig 证明，在函数可以传来传去的语言里，二十三个里有十六个会变简单，或者消失。策略不过是你递过去的一个函数。",
    "There's a darker side to this: knowledge lives in people.":
        "这件事还有阴暗的一面：知识住在人身上。<bookmark mark='a'/>项目的卡车系数，是最少失去几个人就会让它停摆，因为没有别人看得懂他们的代码。<bookmark mark='b'/>在一百三十三个热门开源项目里，将近三分之二的卡车系数是一或二。<bookmark mark='c'/>评审把知识传开，好的文档和测试把它留住，轮流负责各个部分让它一直为大家共有。<bookmark mark='d'/>孤身一人的维护者也是安全隐患。2024年，人们在 xz 里发现了后门，大多数 Linux 系统都装着这个压缩库。它的作者孤军奋战、不堪重负，几年间被一个攻击者结交，对方最后成了共同维护者。",
    "Uncertainty has a shape too, over the life of a project.":
        "在一个项目的一生中，不确定性也有形状。<bookmark mark='a'/>它是一个锥。刚有想法时，真实的工作量可能是估计的四分之一，也可能是四倍。产品定义清楚之后，是一半到两倍。需求齐全时，在百分之五十以内，设计详细时，在百分之十以内。<bookmark mark='b'/>但光靠时间，它不会变窄。靠的是做决定。一个总在拖延决定的项目，不管跑多久，都停在宽的那一头。",
    "Estimates go wrong in one direction, and a picture of a single task shows why.":
        "估计总是朝同一个方向出错，看一看单个任务的图就明白了。<bookmark mark='a'/>它可能稍微提前完成，也可能晚很多。一种叫对数正态的形状很适合这样的时间。<bookmark mark='b'/>假设居中的那个值，也就是中位数，是五天。右边长长的尾巴把平均值拉到了六天。诚实的估计给你的是中位数，日程承受的却是平均值。<bookmark mark='c'/>而且人们想的是最好的情况，而不是上次这样的任务花了多久。Daniel Kahneman 和 Amos Tversky 把这叫做规划谬误。经验治不好它。",
    "How much of this do we really know? Less than you'd think.":
        "这些东西，我们真正知道多少？比你想的要少。<bookmark mark='a'/>有一条著名的曲线说，在生产环境里修一个缺陷的代价，是在设计时修的一百倍。它的源头是上世纪七十年代的几个大项目。<bookmark mark='b'/>2016年，Tim Menzies 和同事们查看了一百七十一个现代项目，没有发现这种效应。<bookmark mark='c'/>Laurent Bossavit 把这个领域引用最多的几个数字追到源头，发现底下几乎什么也没有。<bookmark mark='d'/>所以，凡是关于软件怎么造的说法，都要问问背后的数据，包括这部影片里的说法。",
    "Before a change goes in, someone else reads it.":
        "改动合并之前，要由另一个人读一遍。<bookmark mark='a'/>上世纪七十年代的 IBM，这是正式的会议，逐行走读代码，在测试之前就抓到了许多缺陷。<bookmark mark='b'/>如今它是一份改动清单加一场对话。在微软，开发者说自己评审是为了找缺陷，但大多数意见都是为了弄懂改动。在团队里传开的，是知识。<bookmark mark='c'/>大小很重要。一次看几百行，评审的人做得很好，再多就差了。<bookmark mark='d'/>机械的部分，比如风格和类型，交给机器，每次改动都查。",
    "So here are some obligations beyond the code.":
        "所以，在代码之外还有一些责任。<bookmark mark='a'/>隐私：只收集需要的数据，只用于那个目的，用完就删。2018年，欧盟把它写进了法律。<bookmark mark='b'/>无障碍：让软件配合读屏器能用，只用键盘能用，还有字幕。许多国家有这样的要求，而人人都受益。<bookmark mark='c'/>安全：上世纪八十年代，一台叫 Therac-25 的放射治疗机给病人造成了严重的过量照射。早先的型号有硬件来防止这种事。在这一台上，这件事交给了软件，而软件里有一个竞态条件。Nancy Leveson 的调查至今仍是必读。<bookmark mark='d'/>ACM 的《道德准则》要求计算机从业者避免伤害、诚实、尊重隐私，并彻底审视自己系统的风险。这些都不在工程之外。最安全的系统，出自那些假定自己的代码和所有代码一样含有错误的人。",
    "This is about real people.":
        "这关系到真实的人。<bookmark mark='a'/>从1999年起，一套叫 Horizon 的会计系统显示英国邮局的柜台少了钱。九百多名邮政分局长因盗窃和做假账被起诉，其中大多数是邮局自己提起的。法庭推定计算机是对的。<bookmark mark='b'/>2019年，高等法院的判决认定，Horizon 存在可能造成这类短款的错误和缺陷。此后，一些定罪被推翻，其中有些人那时已经去世。<bookmark mark='c'/>2018年和2019年，两架波音737 MAX 坠毁，三百四十六人丧生。飞行控制软件依据一个出了故障的传感器采取了行动，而飞行员对此被告知得太少。<bookmark mark='d'/>所以，要有证据，要如实面对风险，绝不要让一切都压在一个点上，不管那是一个传感器，还是一个推定。",
    "Almost every program today is mostly other people's code, and that code comes with conditions.":
        "今天几乎每个程序的大部分都是别人的代码，而那些代码是有条件的。<bookmark mark='a'/>有些许可证，比如 MIT 和 Apache，允许你使用、修改和出售，只要保留声明。另一些要求回报。用了 LGPL，你对这个库本身的改动必须保持开放。用了 Richard Stallman 的 GPL，只要你把基于这些代码的程序分发出去，就必须按同样的条款公开源代码。而 AGPL 说，哪怕别人只是通过互联网使用你的程序，也一样。<bookmark mark='b'/>这些是法律义务，构建过程可以替你检查。<bookmark mark='c'/>还有一件怪事。许多行业依赖的代码，往往由几个志愿者维护。2014年，在保护着大部分网络安全的那个库里发现心脏滴血漏洞时，照看它的只有寥寥几个人。",
    "How should the work itself be organized?":
        "工作本身该怎么组织？<bookmark mark='a'/>瀑布模型一个阶段接一个阶段，从需求一直到运行。人们通常把它追溯到 Winston Royce 1970年的一篇论文。可 Royce 画它是为了批评它。测试排在最后，那时犯错代价最大，他说这样做有风险，会招来失败。<bookmark mark='b'/>最后胜出的是短周期的循环，每一轮都以能用的东西收尾，让人们用一用，给出反应。Scrum 把这些周期叫做冲刺，每个几周。Kanban 让卡片在看板上平稳地流动。2001年，十七位从业者在犹他州的一个滑雪胜地碰面，用《敏捷宣言》给这场运动起了名字：可用的软件胜过文档，响应变化胜过遵循计划。",
    "So how much testing is enough? There's a ladder.":
        "那么测试多少才够？这里有一架梯子。<bookmark mark='a'/>拿一行含有三个条件的代码来说。只要它跑过就行，一个测试够了。要让判断两边都走到，要两个。要试遍条件的所有组合，要八个，一般来说是二的 n 次方。<bookmark mark='b'/>中间有个巧妙的办法，叫 MC/DC。对每个条件，你需要一对测试，其中只有这个条件变了，而判断也跟着变。这只要 n 加一个测试，这里是四个，却能说明每个条件都起作用。最关键的飞行软件必须通过它。<bookmark mark='c'/>覆盖率告诉你什么跑过了。变异告诉你什么被检查了。用前者去找没人测过的代码，用后者去找什么也没检查的测试。",
    "That alarm has a name: a flaky test. It passes and fails on the very same code. The usual causes are dull: waiting a fixed time for something slow, depending on the order the tests run in, dates and times, and trusting the order of a collection that has none.":
        "那个警报有个名字：不稳定的测试。同样的代码，它一会儿通过，一会儿失败。常见的原因都很平淡：给慢的事情等一段固定的时间，依赖测试运行的先后，日期和时间，还有指望一个本来无序的集合有顺序。<bookmark mark='a'/>我们在一百八十一个可靠的测试里埋进了八个，按随机顺序把它们一起跑了四百遍。其中一个是受害者：另一个测试弄脏了缓存。在整套里它有一多半的时候失败，单独跑从不失败。另一个需要别的测试先跑。它在整套里有一半时候失败，单独跑则必定失败。<bookmark mark='b'/>就因为这八个，五次运行里有四次以上是红的。把失败的重跑一遍，能掩盖一部分，也教会了所有人无视红色。<bookmark mark='c'/>2016年，John Micco 报告说，在谷歌，大约百分之一点五的测试运行是不稳定的，几乎每六个测试就有一个曾经不稳定过。",
    "One tension runs through all of this. Philip Wadler named it the expression problem.":
        "有一种拉扯贯穿了这一切。Philip Wadler 把它命名为表达式问题。<bookmark mark='a'/>想象一张表。行是数据的种类：数字、和、积。列是能对它们做的事：求值、打印、化简。每一格都是一段代码。<bookmark mark='b'/>面向对象的代码按行存放这张表，一行一个类。新增一种数据只要一个新类，但新增一种操作就得改每一个类。<bookmark mark='c'/>函数式代码按列存放。新增一种操作只要一个函数，但新增一种数据就得改每一个函数。<bookmark mark='d'/>能不能两样都要，既不动旧代码，也不失去编译器的检查？有一些不完全的答案。但先问问自己，你的程序会往哪个方向长。",
    "Industry squeezed decades of advice into five letters.":
        "业界把几十年的建议压缩成了五个字母。<bookmark mark='a'/>透过它所防止的错误，每一个都最容易看懂。S：一个类又排版报告，又查数据库，又发邮件，就有三个改动它的理由。O：到处问“这是哪种类型”的代码，每来一种新类型都得改。L 就是我们的正方形。I：别让每台打印机都承诺会发传真。D 则是刚才那些循环的解药。<bookmark mark='b'/>这些是经验之谈，不是定律。每一条都是从某一侧看到的 Parnas 的隐藏。每一条也都可能做过头，直到一层套一层，却什么也没藏住。",
    "Robert Martin put a number on this.":
        "Robert Martin 给它标上了数字。<bookmark mark='a'/>对每个模块，数一数有多少模块依赖它，它又依赖多少模块。用第二个数除以总数，就是它的不稳定度。如果人人都用一个模块，而它谁也不用，它的不稳定度就是零。改动它代价很大，所以它应该很少需要改。<bookmark mark='b'/>这是整个仓库。大多数模块是场景，得分为一：它们使用库，而没有谁使用它们，所以可以随便改。有几百个靠近零。<bookmark mark='c'/>那些是库的各个包，每个被几百个模块导入，而自己几乎什么也不导入。<bookmark mark='d'/>由此得出 Martin 的建议：去依赖那些比你更少变动的东西。",
    "Bertrand Meyer turned the promise into a contract.":
        "Bertrand Meyer 把承诺变成了契约。<bookmark mark='a'/>调用者先作出承诺：在这里，金额大于零，且不超过余额。这是前置条件。函数也回以承诺：余额恰好减少了这么多。这是后置条件。而不变式在每次操作之前和之后都成立。<bookmark mark='b'/>这能平息争论。前置条件不满足，错在调用者。后置条件不满足，错在函数。<bookmark mark='c'/>程序可以一边运行一边检查这一切。这要花时间，所以许多团队只在测试里检查，正式使用时关掉昂贵的那些。另一些团队一直开着，因为比起悄悄给出错误答案，他们宁可干脆地崩溃。",
    "Barbara Liskov and Stephen Zilles gave Parnas' idea a form that a compiler can enforce.":
        "Barbara Liskov 和 Stephen Zilles 给了 Parnas 的想法一种编译器能强制执行的形式。<bookmark mark='a'/>你只能通过操作来使用数据。怎么存放是私事。这就是抽象数据类型，这里用一个列表来存放一个整数集合。<bookmark mark='b'/>要知道它是对的，需要两样东西。第一，哪些列表是允许的：排好序，没有重复。这叫表示不变式。<bookmark mark='c'/>第二，一个允许的列表代表什么：其中那些数组成的集合。这叫抽象函数。<bookmark mark='d'/>每个操作都必须让列表保持合法，这样别的操作才能依赖它。想知道集合有多大，直接取列表的长度。这之所以可行，只因为没有重复。",
    "In 1972 David Parnas answered with an experiment on paper, and we'll run it for real.":
        "1972年，David Parnas 用一个纸上的实验作了回答，我们来真的跑一遍。<bookmark mark='a'/>这个程序制作索引。拿一份标题清单，把每个标题依次从它的每个词开始写一遍，再把全部结果排序。这样你就能查到任何一个词，并看到它的上下文。<bookmark mark='b'/>最容易想到的设计照着步骤来：一个模块管输入，一个管移位，一个管排序，一个管输出，大家共用同样的表。<bookmark mark='c'/>Parnas 的设计看起来几乎一样，但下刀的地方不同。一个模块掌管各行怎么存放，别人都不知道。另一个掌管移位后的行怎么表示。再一个掌管什么时候排序、怎么排。我们两种都写了，它们输出同样的三十一行。",
    "Eighteen years after Garmisch, Brooks wrote an essay called No Silver Bullet. He split the difficulty of software in two.":
        "加米施会议十八年后，Brooks 写了一篇文章，叫《没有银弹》。他把软件的难处分成两半。<bookmark mark='a'/>一半在问题本身：税法，网络协议，你要模拟的物理。没有工具能把它拿走。他称之为本质的。<bookmark mark='b'/>其余的来自我们怎么造：手工管理内存，等待缓慢的构建，理清乱成一团的代码。他称之为偶然的，更好的语言已经消除了其中很多。<bookmark mark='c'/>Brooks 认为，一旦偶然的部分变小，就没有哪一种技术能在十年之内让你快上十倍。<bookmark mark='d'/>剩下的是困难的问题，而对付它的主要工具是划分：分成能各自理解、各自建造、各自修改的部分。可是，沿着哪条线来分？",
    # ------------------------------------------------------------------ s01_hook
    "In October 1968, about fifty people met in the Bavarian town":
        "1968年10月，大约五十人聚集在巴伐利亚小镇加尔米施（Garmisch），参加一次 NATO 会议，会议的标题是有意挑衅的：<bookmark mark='a'/>“软件工程”。建造桥梁是工程；"
        "而写程序，直到那时还不是。<bookmark mark='b'/>与会者谈到了一场软件危机：大型系统晚交付好几年，严重超出预算，不可靠，而且几乎无法修改。<bookmark mark='c'/>"
        "最著名的例子是 IBM 为 System/360 开发的操作系统，高峰时有一千多人参与。负责管理它的 Fred Brooks 写了一本书，讲述哪里出了问题："
        "《人月神话》（The Mythical Man-Month）。<bookmark mark='d'/>书中最有名的一句话是 Brooks 定律：向一个已经延期的软件项目增加人手，只会让它更加延期。"
        "我们会用模拟和数据来检验这一点，以及其他许多说法。",
    "This part is about software as something large and":
        "这一部分讲的是作为庞大而长寿之物的软件：由许多人建造，也由许多人修改。所以第一件标本，就是制作这个系列的软件本身。<bookmark mark='a'/>"
        "每个方块是这个代码库里的一个 Python 模块，按它所在的位置着色：共享库、各个系列的场景、工具，以及测试。<bookmark mark='b'/>在我们写这一部分的那天，它有两千六百个模块、六十万行代码，"
        "由五千五百多条导入（import）连在一起。<bookmark mark='c'/>我们会像测量任何其他系统一样测量它：它的依赖、它的环，以及它自己的规则被打破的地方。它有五个导入环，"
        "还有三条导入在层与层之间走错了方向。<bookmark mark='d'/>它还有一段历史：第一个月里一千三百次提交，每一次都有记录。我们会从中挖掘出一种任何导入语句都显示不出来的耦合。"
        "按工业标准，这不是一个大型系统，但它已经大到足以展示这一部分里的每一个问题。",
    "This is Part 40 of Computer Science, Built, and the start of":
        "这是计算机科学，从零搭建，第40部分，也是第八幕“构建软件”的开始。<bookmark mark='a'/>我们从这门学科起步的地方开始：复杂性，"
        "以及 David Parnas 把程序划分为模块的准则，并通过用两种方式构建同一个程序来检验它。然后是抽象与契约；耦合，在这个代码库上测量；工业界的设计原则与模式；测试，以及如何判断测试到底好不好；"
        "还有人的一面：评审、流程、团队，以及那些总是朝同一个方向出错的估算。",
    # ------------------------------------------------------------------ s02_parnas
    "Chapter one. Complexity, and Parnas' rule.":
        "第一章。复杂性，以及 Parnas 的准则。",
    "Eighteen years after Garmisch, Brooks wrote an essay called":
        "加尔米施会议十八年后，Brooks 写了一篇文章，题为《没有银弹》（No Silver Bullet）。他把软件的困难一分为二。<bookmark mark='a'/>本质复杂性存在于问题本身："
        "税法、网络协议、被模拟的物理过程。没有任何工具能消除它。<bookmark mark='b'/>偶然复杂性存在于我们构建的方式之中：手工管理内存、等待缓慢的构建、理清纠缠的代码。"
        "高级语言、第13部分的编译器和第15部分的垃圾回收器，已经消除了其中很大一部分。<bookmark mark='c'/>Brooks 认为，一旦偶然的部分已经很小，"
        "就没有任何单一技术能在十年之内带来十倍的提升。<bookmark mark='d'/>剩下的是本质复杂性，而对付它的主要工具是分解：把系统拆成若干部分，每一部分都能单独地被理解、构建和修改。但是，"
        "该沿着哪些线来拆呢？",
    "In 1972 David Parnas answered with an experiment on paper,":
        "1972年，David Parnas 用一个纸上的实验给出了回答，而我们会真正把它运行一遍。<bookmark mark='a'/>这个程序是一个上下文关键词索引，也就是 KWIC：取一组标题，"
        "为每个标题生成所有的循环移位，再把它们全部按字母顺序打印出来，这样每个词都能在上下文中查到。<bookmark mark='b'/>显而易见的分解方式沿着流程图走：每个处理步骤一个模块，"
        "输入、移位、排序、输出，全都读写共享的单词表和位置表。<bookmark mark='c'/>Parnas 的分解看上去几乎一样，但切法不同。一个模块，即行存储，掌管行如何存储，其他人都不知道。"
        "另一个模块掌管循环移位如何表示；还有一个掌管排序在何时、以何种方式进行。我们在这个代码库里把两种都写了出来，它们输出同样的三十一行。",
    "Now change one design decision, as Parnas did. <bookmark":
        "现在，像 Parnas 那样，改变一个设计决策。<bookmark mark='a'/>为了节省内存，把每个词存成词汇表里的一个编号。<bookmark mark='b'/>在流程图设计里，"
        "五个模块中有三个直接读取单词表，所以这三个都必须重写，一共十六行。<bookmark mark='c'/>在 Parnas 的设计里，只有一个模块要改：行存储，九行。其他人从来不知道词是怎么存储的。",
    "We made four of Parnas' changes to both programs and checked":
        "我们对两个程序都做了 Parnas 提出的四项修改，并把每个变体都与原来的索引进行了核对。<bookmark mark='a'/>改变输入格式，在两种设计里都只涉及一个模块，"
        "因为两者都把读取输入放在同一个地方。把移位完整存储，而不是存成位置：三个模块对一个。按需排序，而不是一次全部排好：两个对一个。<bookmark mark='b'/>每一次，一项修改的代价，"
        "都等于知道这个被修改的决策的模块数目。",
    "Parnas stated the principle in one sentence. <bookmark":
        "Parnas 用一句话陈述了这条原则。<bookmark mark='a'/>先列出那些困难的设计决策，或者可能会改变的决策，然后设计每个模块，让它对其他模块隐藏其中的一个。"
        "<bookmark mark='b'/>一个模块所承诺的，是它的接口；其余的一切，都是它的秘密。<bookmark mark='c'/>John Ousterhout 把最好的模块称为深模块："
        "在大量功能之上，只有一个小小的接口，就像 Unix 的那几个调用，open、read、write、seek 和 close，挡在第34部分的整个文件系统前面。<bookmark mark='d'/>"
        "这一部分的大部分内容，都是 Parnas 思想的变奏：契约精确地陈述接口，耦合衡量有多少东西从接口中泄漏出去，而测试把接口固定下来。",
    # ------------------------------------------------------------------ s03_abstraction
    "Chapter two. Abstraction and contracts.":
        "第二章。抽象与契约。",
    "Barbara Liskov and Stephen Zilles gave Parnas' idea a form a":
        "Barbara Liskov 和 Stephen Zilles 为 Parnas 的思想赋予了一种编译器能够强制执行的形式。<bookmark mark='a'/>"
        "一个抽象数据类型只通过它的操作为人所知；它的表示是私有的。这里，一个整数集合用一个列表来表示。<bookmark mark='b'/>有两项推理使这样一个类型正确。表示不变式规定哪些列表是合法的："
        "有序，且没有重复。<bookmark mark='c'/>抽象函数规定一个合法的列表意味着什么：由它的元素组成的集合。<bookmark mark='d'/>每个操作都必须保持这个不变式，"
        "然后其他操作就可以依赖它：size 可以直接返回列表的长度，因为不变式保证了没有重复。Liskov 后来因为这项工作获得了图灵奖。",
    "Bertrand Meyer turned interfaces into contracts. <bookmark":
        "Bertrand Meyer 把接口变成了契约。<bookmark mark='a'/>前置条件是调用者必须保证的：这里是一个正的金额，且不大于余额。后置条件是函数随后反过来保证的："
        "余额恰好减少了这个金额。不变式则在每个操作之前和之后都成立。<bookmark mark='b'/>契约能平息争论：如果前置条件不满足，错误在调用者；如果后置条件不满足，错误在实现。"
        "<bookmark mark='c'/>它们就是 Hoare 逻辑的三元组，第54部分会证明它们，只不过这里改为在运行时检查：断言、类型检查器，以及 Eiffel 和 Ada 这类语言里的契约子句。"
        "检查契约要花时间，所以许多团队在测试和调试构建中检查它们，在生产环境中关掉代价高的那些；另一些团队则一直开着，宁可清清楚楚地崩溃，也不要悄无声息的错误结果。",
    "Inheritance adds a trap. A square is a rectangle in":
        "继承带来了一个陷阱。在几何里，正方形是一种长方形。<bookmark mark='a'/>那么就让 Square 成为 Rectangle 的子类，并且每当设置任意一条边时，就同时修改两条边，"
        "让它们保持相等。<bookmark mark='b'/>一个为长方形编写的客户端期望：在把宽度设为 w、高度设为 h 之后，面积是 w 乘以 h。我们像 QuickCheck 那样，"
        "用随机输入测试了这条性质。<bookmark mark='c'/>在长方形上，它一千次里成立一千次。在正方形上，第一次尝试就失败了，而收缩找到了最小的失败用例：宽度为零，高度为一，面积为一。"
        "<bookmark mark='d'/>Barbara Liskov 和 Jeannette Wing 在1994年把这条规则表述得很精确。子类型要求的不能比父类型多，承诺的不能比父类型少，"
        "必须保持它的不变式，而且不能增加改变状态的新方式。Square 就增加了一种：设置宽度会改变高度。在代码里，它不是一个长方形。",
    "Contracts describe interfaces at one moment, but interfaces":
        "契约描述的是某一时刻的接口，但接口会存活许多年。<bookmark mark='a'/>里面是有文档记载的行为。围绕着它的，是用户能观察到的其他一切："
        "时间、错误信息的文本、遍历一个集合的顺序、舍入方式，甚至还有那些 bug。<bookmark mark='b'/>Google 的 Hyrum Wright 把它总结成一条定律：只要用户足够多，"
        "每一种可观察到的行为都会被某个人所依赖，不管契约怎么说。改动其中任何一点，都会让某个人出问题。<bookmark mark='c'/>语义化版本试图让变化一目了然：不兼容的修改提升主版本号，"
        "新增功能提升次版本号，修复提升补丁号；第41部分会去解决由此产生的约束难题。<bookmark mark='d'/>一个真实的例子：Python 的字典从3.6版开始保持插入顺序，"
        "这原本只是一种新实现的偶然结果。后来依赖它的代码太多了，于是3.7版把它变成了语言的一部分。",
    # ------------------------------------------------------------------ s04_coupling
    "Chapter three. Coupling, measured.":
        "第三章。耦合，量出来。",
    "This repository has a layered design, a rule that no file":
        "这个代码库采用分层设计：这条规则没有写在任何文件里，但每个文件都应当遵守。<bookmark mark='a'/>库，也就是 explainer，存放共享的仪器："
        "Pebble 机器、各种模拟器、绘图辅助代码。场景，放在 videos 里，使用这个库。<bookmark mark='b'/>两千多条导入是向下的，从场景指向库，理应如此。"
        "<bookmark mark='c'/>还有三条是向上的。其中两条来自同一个库模块，它负责加载那三十部小说，伸手进入第一部 AI 视频，去复用那里的代码。今天它能工作；但这意味着离开那部视频，这个库就没法用，"
        "而对那部视频的一次修改，就可能破坏每一个加载小说的部分。第三条，正是数出这些箭头的那个模块：我们自己的测量工具，打破了它所检查的规则。<bookmark mark='d'/>工具和测试位于库的旁边，也同样依赖它。",
    "Robert Martin turned coupling into numbers. <bookmark":
        "Robert Martin 把耦合变成了数字。<bookmark mark='a'/>对每个模块，数一数依赖它的模块，即传入耦合，以及它所依赖的模块，即传出耦合。它的不稳定度，是第二个数除以两者之和。"
        "一个人人都用、自己却什么都不用的模块是稳定的：修改它代价高昂，所以它应该很少需要修改。<bookmark mark='b'/>这是整个代码库上的分布。大多数模块，也就是那些场景本身，不稳定度是一："
        "它们使用库，却没有谁使用它们，所以可以自由地修改。有几百个模块接近零。<bookmark mark='c'/>这些是被依赖得最多的：库里的各个包，每个都被几百个模块导入，自己却几乎什么都不导入。"
        "<bookmark mark='d'/>这就是 Martin 的稳定依赖原则在实践中的样子：朝着稳定的方向依赖，永远不要依赖一个可能比你变得更频繁的东西。",
    "Strongly connected components, Part 18's algorithm, find the":
        "强连通分量，也就是第18部分的算法，能找出这些环。<bookmark mark='a'/>这个代码库有五个。其中四个在单个 AI 视频内部，一个计算脚本和它的辅助模块互相导入。第一个则在库本身里："
        "它的根包、旁白引擎和配音场景彼此导入，围成一个环。<bookmark mark='b'/>一个环会把它的模块熔成一体：没有一个能单独地被测试、复用或理解，而且它们加载的顺序开始变得要紧。"
        "<bookmark mark='c'/>标准的解药是依赖倒置。当高层策略调用一个低层细节，而这个细节又需要这个策略时，就给策略一个接口，让细节去依赖这个接口。现在两个箭头都指向抽象，环就被打破了。",
    "Imports show only one kind of coupling. Version control":
        "导入只显示了一种耦合。版本控制显示了另一种。<bookmark mark='a'/>Harald Gall 和同事们在1998年提出，去寻找那些在同一次提交中一起变化的文件。"
        "我们挖掘了这个代码库的历史。<bookmark mark='b'/>每一次修改项目说明文件的提交，也都修改了系列教学大纲，而且几乎每一次都修改了系列计划。原因很平凡："
        "这三个文件都记录着已经建成了多少部分。<bookmark mark='c'/>一个事实存放在三个地方，于是每新增一部分，都要编辑这三个文件，而忘掉一个，它们就会互相矛盾。"
        "重构方面的书把这叫作霰弹式修改。解药是单一的事实来源，其他的都由它生成。我们自己的流程，就带有这一章教你去发现的那种坏味道。",
    # ------------------------------------------------------------------ s05_design
    "Chapter four. Design, in the large and the small.":
        "第四章。设计，大处与小处。",
    "Industry condensed decades of design advice into five":
        "业界把几十年的设计经验浓缩成了五个字母，由 Robert Martin 推广开来。<bookmark mark='a'/>每一条原则，都最容易从它所防止的错误入手来理解。单一职责：一个类既要格式化报表、又要查询数据库、还要发送邮件，"
        "它就有三个需要改动的理由。开闭原则：按类型做分支的代码，每增加一种新情况都必须修改。里氏替换，就是我们那个正方形的例子。接口隔离：不要强迫每一台打印机都去实现传真功能。而依赖倒置，正是治疗上一章那些循环依赖的良方。"
        "<bookmark mark='b'/>它们是经验法则，不是定律。每一条都是从某个侧面看到的 Parnas 的信息隐藏；每一条也都可能用过了头，变成一层又一层什么也没隐藏的间接层。",
    "In 1994 four authors, the Gang of Four, catalogued design":
        "一九九四年，四位作者，也就是 Gang of Four，整理出了一份设计模式的目录：那些反复出现的解决方案，被起了名字，好让人们能够谈论它们。<bookmark mark='a'/>其中很多我们已经用过了。"
        "策略模式在同一个接口后面替换算法，就像第37部分里的拥塞控制器。观察者模式在发生变化时通知订阅者。访问者模式遍历一棵类型固定的树，就像第13部分编译器的那些遍。适配器、装饰器和工厂，分别负责包装、扩展和选择。"
        "<bookmark mark='b'/>很多模式之所以存在，是因为一九九四年的语言缺少某些特性。Peter Norvig 指出，在拥有一等函数的语言里，二十三个模式中有十六个会变得无形，或者更加简单："
        "一个策略，不过就是作为参数传进去的一个函数。",
    "One tension underlies much of design, and Philip Wadler":
        "有一种张力贯穿了设计的方方面面，Philip Wadler 给它起了名字，叫作表达式问题。<bookmark mark='a'/>想象一张表：每一行是一种数据，这里是数字、和与积；每一列是一种操作："
        "求值、打印、化简。每个格子里都是一段代码。<bookmark mark='b'/>面向对象的代码按行来存放这张表：每个类保存自己的那一行。新增一种数据只需要一个新类，但新增一种操作，就得修改每一个类。"
        "<bookmark mark='c'/>函数式的代码，借助第14部分的代数数据类型，按列来存放这张表。新增一种操作只需要一个函数，但新增一种数据，就得修改每一个函数。<bookmark mark='d'/>问题在于如何两者兼得："
        "既不改动旧代码，也不丢失类型安全。类型类、对象代数和多重方法都只是部分的答案；你的程序会沿着哪条轴增长，才是真正的设计决策。",
    "Industry has also absorbed functional ideas. <bookmark":
        "业界也吸收了函数式的思想。<bookmark mark='a'/>左边是一个订单，带有两个标志位和一个可选的物流单号：一共八种组合，其中包括一个既已付款、又已取消的订单。右边是一个类型，恰好只有业务所允许的四种形态。"
        "Yaron Minsky 的口号是：让非法状态无法表示，这样一整类 bug 就根本写不出来。<bookmark mark='b'/>Gary Bernhardt 的设计把每一个决策都放进纯函数里，"
        "这些函数可以用普通的值来测试；而输入、输出和时间，则放在包裹着它们的一层薄薄的外壳里。<bookmark mark='c'/>不可变的值还可以在线程之间共享，这正是第33部分最难的问题；它们也可以放心地缓存。",
    # ------------------------------------------------------------------ s06_testing
    "Chapter five. Testing, and tests that lie.":
        "第五章。测试，以及会说谎的测试。",
    "Tests are how a team keeps an interface from silently":
        "测试，是一个团队防止接口悄悄改变的手段。<bookmark mark='a'/>Mike Cohn 的测试金字塔告诉我们该怎样分配它们：大量小型的单元测试，每个在几毫秒内检查一个模块；少一些的集成测试，"
        "把真实的模块连接起来；再加上屈指可数的几个端到端测试，像用户那样驱动整个系统。<bookmark mark='b'/>要单独测试一个模块，就要把它的依赖换成测试替身：伪造对象真的能工作，比如一个内存数据库；"
        "桩返回预先准备好的答案；模拟对象则记录自己是如何被调用的。<bookmark mark='c'/>测试替身让测试又快又可重复，但也有代价：它们可能会渐渐偏离自己所模仿的那个真实对象。",
    "A flaky test passes and fails on the same code. Qingzhou Luo":
        "不稳定测试（flaky test），就是在同一份代码上时而通过、时而失败的测试。Qingzhou Luo 和同事研究了开源项目中的数百个这样的测试，找出了常见的原因：对异步的操作只等待一段固定的时间；"
        "测试依赖于运行的顺序；时间和日期；以及假定无序的集合有某种顺序。<bookmark mark='a'/>我们把八个这样的测试混进一百八十一个正常的测试里，以随机的顺序把整套测试运行了四百次。"
        "被污染的缓存的那个受害者，在整套测试中失败的次数超过一半，单独运行时却从不失败；而那个需要别的测试先替它设好状态的测试，在整套测试中有一半时间失败，单独运行时则总是失败。"
        "<bookmark mark='b'/>一百八十九个测试中只有八个不稳定，却让超过五分之四的运行变红。自动重跑能掩盖一部分失败，包括那个顺序问题，同时也教会了每个人对红色视而不见。"
        "<bookmark mark='c'/>在 Google 的规模上，John Micco 在二零一六年报告说，所有测试运行中大约百分之一点五是不稳定的，而且将近六分之一的测试曾经在某个时候不稳定过。",
    "When a test fails only after others, which one is to blame?":
        "当一个测试只在其他测试之后运行才失败时，该怪谁呢？<bookmark mark='a'/>在一个失败的顺序里，受害者之前运行了一百五十九个测试。<bookmark mark='b'/>先运行其中的前一半，"
        "再运行受害者。如果它还是失败，污染者就在这一半里；否则就在另一半里。然后再对半分。<bookmark mark='c'/>只需七次运行，而不是一百五十九次，罪魁祸首就找到了：那个在共享缓存里留下了一个管理员的测试。"
        "这就是第16部分的二分查找，用在了测试套件上。<bookmark mark='d'/>修复的办法枯燥而有效：每个测试都重置共享状态；等待条件成立，而不是等待固定的时间；把时钟注入进来；比较之前先排序。",
    "Tests check the inputs someone thought of. Fuzzing tries the":
        "测试检查的是有人想到过的输入。模糊测试尝试的，是谁都没想到的那些。<bookmark mark='a'/>一九九零年，Barton Miller 把随机字符喂给 Unix 的工具程序，弄崩了其中大约四分之一。"
        "我们对 Pebble 的汇编器做了同样的事，只是更细心一些：用真实的指令名和操作数形式，构造了两万个随机程序。<bookmark mark='b'/>它的契约是：要么汇编这个程序，要么拒绝它，"
        "并给出一条指明出错行的错误信息。大多数程序都被干净利落地拒绝了。但有七千多个导致了崩溃，崩在代码里二十四个不同的地方。<bookmark mark='c'/>最小的例子令人尴尬：一条没有操作数的 add，"
        "一个后面什么都没有的点 equ。汇编器没有给出干净的错误，而是由 Python 从它的深处抛出一个索引错误。每一个单元测试都通过了；可没有一个尝试过这种情况。<bookmark mark='d'/>覆盖率引导的模糊测试工具，"
        "比如 AFL 和 libFuzzer，会把随机输入引向尚未到达的代码，它们已经在广泛使用的软件中发现了成千上万个安全漏洞。",
    # ------------------------------------------------------------------ s07_mutation
    "Chapter six. Testing the tests.":
        "第六章。测试测试本身。",
    "Tests check the code; what checks the tests? <bookmark":
        "测试检查代码；那么，谁来检查测试呢？<bookmark mark='a'/>通常的答案是覆盖率：测试运行到的代码行所占的比例。但运行了一行代码，并不等于检查了它。一个调用了函数、却忽略返回结果的测试，"
        "也覆盖了它经过的每一行。<bookmark mark='b'/>一九七八年，Richard DeMillo、Richard Lipton 和 Fred Sayward 提出了一种更犀利的度量。"
        "制造出程序的许多个略有错误的小版本，叫作变异体，每个只带一处故意的改动：把小于等于换成小于，把减号换成加号，让一个常数差一。然后在每个变异体上运行测试。<bookmark mark='c'/>如果测试失败，"
        "这个变异体就被杀死了。如果测试通过，它就存活了下来：这是一个错误的程序，而测试套件却分辨不出它和正确的程序有什么不同。<bookmark mark='d'/>少数存活者是等价的，行为和原程序完全一样；"
        "而判断哪些是等价的，根据第25部分的莱斯定理，在一般情况下是不可判定的。",
    "We turned this on a real module of this repository: the":
        "我们把这个方法用在了本仓库里一个真实的模块上：第6部分的 Pebble 汇编器，以及它的单元测试，这些测试全部通过。<bookmark mark='a'/>我们的变异工具每次在一个位置改写汇编器的语法树，"
        "涉及比较、算术、逻辑和整数常量，一共生成了一百四十六个变异体，并在每一个上运行测试。<bookmark mark='b'/>这些测试运行到了汇编器百分之七十七的语句，听起来还算体面。但它们只杀死了百分之六十二的变异体。"
        "<bookmark mark='c'/>大多数存活者位于测试从未运行过的代码行上：错误处理路径，以及没人测试过的伪指令。有十个更糟糕。它们改动的是测试确实运行过的代码行，而测试依然通过。",
    "The ten are worth reading. <bookmark mark='a'/> One makes a":
        "这十个值得细读。<bookmark mark='a'/>其中一个让点 word 伪指令为每个字保留五个字节，而不是四个。测试用到了点 word，却从不检查它后面某个位置的地址，于是一个坏掉的汇编器也能通过。"
        "<bookmark mark='b'/>还有几个让跳转和返回这两条伪指令覆盖掉返回地址寄存器；之后没有任何测试去查看它。<bookmark mark='c'/>每一个存活者都对应着一个缺失的测试，"
        "补救的办法是对效果做断言，而不只是把代码跑一遍。<bookmark mark='d'/>变异测试过去太慢，没法在工业界使用。如今 Google 在代码评审中运行它，在每次变更上给开发者展示几个相关的存活变异体，"
        "而他们当中很多人会把缺失的测试补上。",
    "Coverage criteria form a ladder. <bookmark mark='a'/> Take":
        "覆盖准则构成了一架梯子。<bookmark mark='a'/>拿一行带有三个条件的代码来说。语句覆盖只需要一个运行到它的测试。分支覆盖需要判定的两个方向都走到：两个测试。条件的全部组合则需要八个，"
        "一般来说是二的 n 次方。<bookmark mark='b'/>介于两者之间的是 MC/DC，也就是修正条件判定覆盖：对每一个条件，都要有一对测试，其中只有这个条件发生变化，而判定的结果也随之改变。"
        "这只需要 n 加一个测试，这里是四个，却能表明每一个条件都起作用。航空业的标准要求最关键的飞行软件必须达到它。<bookmark mark='c'/>覆盖率说明什么被运行了；变异测试说明什么被检查了。"
        "用前者找出没人测试过的代码，用后者找出什么也没检查的测试。",
    # ------------------------------------------------------------------ s08_change
    "Chapter seven. Changing code that works.":
        "第七章。修改能工作的代码。",
    "Most of a programmer's working life is spent changing code":
        "程序员职业生涯的大部分时间，都花在修改已经能正常工作的代码上。<bookmark mark='a'/>William Opdyke 在一九九二年的论文中定义了重构：可以证明保持行为不变的结构改动，"
        "以一个个有名字的小步骤来完成。这里，通过提取两个函数，把一段价格计算拆分开来。调用者能观察到的一切都没有改变；而下一次改动，也就是加入一种新的折扣，现在只会触及一个小函数。<bookmark mark='b'/>对于没人看得懂的代码，"
        "Michael Feathers 的第一步是编写特征测试：把代码现在的行为记录下来，不管它是对是错，在调整结构的过程中保持它不变。<bookmark mark='c'/>代码坏味道，比如过长的函数、重复的逻辑、一个什么都知道的类，"
        "提示你该从哪里下手；但它们只是症状，而不是证据。",
    "Ward Cunningham compared shipping code you know is not right":
        "Ward Cunningham 把发布明知不对的代码，比作借钱。<bookmark mark='a'/>我们把这个比喻做成了一个小模型。一个团队在干净的代码上，每周交付十个点的功能。每一个仓促发布的功能都会增加债务，"
        "而债务会拖慢之后所有的工作：这就是利息。花在重构上的时间，则用来偿还它。<bookmark mark='b'/>一个从不重构的团队，一个季度之后处于领先，两年之后却远远落后，只能以最初速度的三分之一缓慢爬行。"
        "把五分之一的时间花在清理上，交付得最多。花得更多，同样会吃亏。<bookmark mark='c'/>这是一个比喻的模型，而不是数据。曲线的形状才是教训：债务是一笔贷款，和贷款一样，它可能值得去借，"
        "前提是你知道利率，并且计划好偿还。",
    "Much of what the field knows about change rests on":
        "这个领域关于变更的许多认识，所依据的东西少得惊人。<bookmark mark='a'/>有一条著名的曲线说，在生产环境中修复一个缺陷的成本，是在设计阶段修复的一百倍。"
        "它可以追溯到 Barry Boehm 在二十世纪七十年代从少数几个大型项目得到的数据。<bookmark mark='b'/>二零一六年，Tim Menzies 和同事考察了一百七十一个现代项目，"
        "并没有发现这样的效应：修复一个问题所需的工作量，并没有随着发现它的阶段而增长。<bookmark mark='c'/>Laurent Bossavit 把这个领域里几个被引用最多的数字追溯到它们的来源，"
        "发现底下几乎没有什么支撑。<bookmark mark='d'/>值得保持的习惯是：对任何关于软件如何构建的说法，都追问背后的数据，包括这一部分里的说法。",
    # ------------------------------------------------------------------ s09_process
    "Chapter eight. Review and process.":
        "第八章。评审与流程。",
    "Before a change is merged, someone else reads it. <bookmark":
        "一项变更在合并之前，要先由别人读一遍。<bookmark mark='a'/>二十世纪七十年代，Michael Fagan 在 IBM 推行的代码检查是正式的会议，逐行走查代码，在测试之前就发现了许多缺陷。"
        "<bookmark mark='b'/>现代的代码评审要轻量得多：一份差异，加上一场对话。Alberto Bacchelli 和 Christian Bird 在 Microsoft 研究它时，"
        "开发者说他们评审是为了发现缺陷，但大多数评论关注的是理解这项变更、替代方案和代码风格。最大的收益，是知识在团队中的传播。<bookmark mark='c'/>规模很重要：评审者一次看几百行代码时表现良好，"
        "阅读速度是每小时几百行；超出这个范围，效果就很差。<bookmark mark='d'/>机械性的部分应该交给机器：格式化工具、lint 工具、类型检查器，以及第54部分的静态分析，在每一次变更上运行。",
    "How should the work itself be organized? <bookmark":
        "工作本身该怎样组织？<bookmark mark='a'/>瀑布模型从需求到运维，一个阶段接一个阶段地走。人们通常把它追溯到 Winston Royce 1970年的论文。可是 Royce 画出它，是为了批评它。测试排在最后，而那时犯错的代价最高，他说这样有风险，是在招致失败。<bookmark mark='b'/>最后胜出的做法是短周期地循环，每个周期结束时都有能用的东西，让人们去用、去反馈。Scrum 把这些周期叫冲刺，每个几周。Kanban 让卡片在看板上稳定地流动。2001年，十七位从业者在犹他州的一个滑雪场碰面，用敏捷宣言给这场运动起了名字：可用的软件重于文档，响应变化重于遵循计划。",
    "Kanban's central rule is a limit on work in progress, and":
        "Kanban 的核心规则是限制在制品的数量，而第31部分的排队论解释了其中的原因。<bookmark mark='a'/>我们模拟了四个人，他们随机地接收新的工作项，平均每十天来八项，每项需要四天的工作量，"
        "而且同时处理多项时，每多一项都会损失一点专注力。没有限制时，每个人都把所有事情都开了头：最终有一千多项处于进行中，产出崩溃，一项工作要花上好几年。<bookmark mark='b'/>限制为八项时，"
        "吞吐量与到达量持平，一项工作一旦开始，大约六天就能完成。更紧的限制会进一步缩短这个时间，而在待办列表里的等待则会变长：从提出请求到完成，始终大约是十天。<bookmark mark='c'/>这就是利特尔法则，"
        "L 等于 lambda 乘以 W：在给定的吞吐量下，每项工作处于进行中的时间，与进行中的项数成正比。别再忙着开始，开始专注完成。",
    "Can delivery be measured at all? Nicole Forsgren, Jez Humble":
        "交付能被衡量吗？Nicole Forsgren、Jez Humble 和 Gene Kim 基于多年来对数万名从业者的调查，提出了四个数字。<bookmark mark='a'/>一个团队多久部署一次；"
        "一项变更从提交到上线需要多长时间；有多大比例的变更会导致故障；以及恢复服务需要多长时间。在他们二零一九年的报告中，精英团队每天部署许多次，一天之内就能交付变更，最多百分之十五的变更导致故障，"
        "并能在一小时内恢复。<bookmark mark='b'/>引人注目的发现是，速度和稳定性并不是此消彼长的关系：部署最频繁的团队，故障也最少。小而频繁的变更，更容易评审、测试和撤销。"
        "<bookmark mark='c'/>还有来自经济学家 Charles Goodhart 的一句告诫：一项指标一旦变成目标，它就不再是一个好的指标。",
    "How often should a developer's work be merged into everyone":
        "一个开发者的工作，应该多久合并进其他所有人的工作一次？<bookmark mark='a'/>我们模拟了十个人编辑四百个文件，其中少数几个是热点文件，每人每天编辑六次，每个人都在自己的分支上工作，"
        "并按固定的间隔合并回去。所谓冲突，就是两个分支修改了同一个文件的同一个区域。<bookmark mark='b'/>每小时合并一次，几乎什么都不会冲突。每天合并一次，三分之一的合并会有冲突，"
        "但都很轻微。每周合并一次，几乎每次合并都会冲突，要解决的冲突多达十一处。而且按每周的工作来算，分支存活得越久，冲突就越多：每天合并时每周三次，两周的分支则是每周十五次。<bookmark mark='c'/>这就是支持持续集成的理由，"
        "也就是 Kent Beck 和 Martin Fowler 提倡的做法：至少每天合并一次到主线，并在每次合并时运行测试。小而频繁的合并，不只是每一次更便宜，总的代价也更低。",
# ------------------------------------------------------------------ s10_people
"Chapter nine. Teams.":
    "第九章：团队。",
"In 1968 Melvin Conway observed that organizations produce":
    "1968年，Melvin Conway 观察到：组织设计出的系统，形状就像组织自身。<bookmark mark='a'/>三个团队，按照成员之间的沟通方式彼此相连，就会造出三个以同样方式相连的模块。"
    "<bookmark mark='b'/>从不沟通的团队，造出的模块彼此对不上；而一个由三个团队共同拥有的模块，修改起来很慢。<bookmark mark='c'/>如今，公司会有意地利用这条定律，这就是逆康威策略："
    "先定下架构，再按架构来划分团队，每个服务一个团队。<bookmark mark='d'/>这有证据支持：一项针对 Windows Vista 的研究发现，衡量组织的指标，也就是有多少人、多少团队改动过一个组件，"
    "比衡量代码的指标更能预测哪些组件会出故障。",
"Brooks gave the arithmetic behind his law. <bookmark":
    "Brooks 给出了他那条定律背后的算术。<bookmark mark='a'/>工作可以分给 n 个人，但如果每两个人之间都要协调，沟通渠道就有 n 乘以 n 减一、再除以二条：三个人有三条，五个人有十条，"
    "八个人有二十八条，十二个人有六十六条。<bookmark mark='b'/>工作量按 n 分之一缩小，交谈却按 n 的平方增长。<bookmark mark='c'/>因此要用小团队，团队之间的接口要窄，"
    "这就是把 Parnas 的准则用在人身上；还有 Amazon 的规矩：一个团队要小到两个披萨就能喂饱。",
"Is Brooks' law true? We built a model with his mechanisms":
    "布鲁克斯定律是真的吗？我们按照他说的机制搭了一个模型，别的什么都没加。<bookmark mark='a'/>六个人，一百二十人月的工作量。新人需要六个月才能达到全速，而在学习期间，他们要占用一位有经验的同事一半的时间；"
    "每两个人之间都要为协调付出一点小小的代价。不做任何调整，项目在第二十二个月结束。<bookmark mark='b'/>在第二个月加入四个人，项目在第十八个月结束。"
    "<bookmark mark='c'/>在第十六个月加入同样的四个人，这时剩下的时间比他们的上手期还短，项目结束得反而比没人加入时更晚。所以这条定律成立，但带着一个 Brooks 暗含的条件："
    "它适用于项目已经延期、而新人在项目结束前无法形成生产力的情况。<bookmark mark='d'/>而如果从一开始就加人，人越多越有帮助，直到协调的开销占了上风：在这个模型里，二十四人的团队最快，"
    "四十人反而更慢。",
"Conway's law has a darker corollary: knowledge lives in":
    "康威定律还有一个更阴暗的推论：知识存在于人身上。<bookmark mark='a'/>一个项目的卡车因子，是指最少失去几个人，项目就会停摆，因为没有别人懂他们的代码。"
    "<bookmark mark='b'/>Guilherme Avelino 和同事为一百三十三个流行的开源项目估算了这个数：将近三分之二的项目，卡车因子只有一或二。<bookmark mark='c'/>补救的办法，"
    "还是这一部分反复遇到的那些：评审让知识扩散开来，有文档的接口和起解释作用的测试把知识保存下来，而轮换谁来改哪一部分，则让知识保持共享。<bookmark mark='d'/>而孤身一人的维护者，也是一种安全风险。"
    "2024年，人们在 xz 里发现了一个后门。xz 是一个压缩库，大多数 Linux 系统上都有它；它的作者工作过度、孤立无援，一名攻击者花了好几年和他交上朋友，最后成了共同维护者。"
    "第61部分会再回到这件事。",
# ------------------------------------------------------------------ s11_estimation
"Chapter ten. Estimates.":
    "第十章：估算。",
"Estimates fail in a consistent direction, and a picture of":
    "估算总是朝同一个方向出错，而一张关于单个任务的图，就能解释其中的大部分原因。<bookmark mark='a'/>一个任务要花多长时间，分布是偏斜的：它可能提前一点完成，也可能在冒出意外情况时拖得很晚。"
    "对数正态分布能很好地拟合这类工期。<bookmark mark='b'/>如果最可能的值，也就是中位数，是五天，那么均值就是六天，因为右边有一条长尾。诚实的估算给出的是中位数；而日程实际经历的是均值。"
    "<bookmark mark='c'/>而且，人们会锚定在眼前这个任务的最好情况上，而不是参考以往类似的任务实际花了多久：Daniel Kahneman 和 Amos Tversky 把这叫作规划谬误。"
    "它经得住经验的检验：明知自己上几个项目都延期了的人，仍然期待这一个能按时完成。",
"Now plan a project of twenty such tasks, each with a median":
    "现在规划一个由二十个这样的任务组成的项目，每个任务的中位数都是五天，然后把它模拟十万次。<bookmark mark='a'/>如果一个接一个地做，计划说要一百天。分散程度不大时，项目只有大约四分之一的情况能按计划完成；"
    "按我们画出的分散程度，八次里只有一次；分散程度很大时，二十五次里只有一次，而且糟糕的情况会拖到计划的两倍半。<bookmark mark='b'/>把工作拆成几条并行的工作流，情况反而更糟：项目要等最慢的那条工作流结束才算结束，"
    "这是一个最大值，就像第39部分里扇出的长尾。有四条工作流时，一百次里只有一次能按计划完成。",
"What helps? <bookmark mark='a'/> Give a range, or a":
    "怎样才有帮助？<bookmark mark='a'/>给出一个范围，或者一个百分位数，而不是一个日期：有百分之八十的把握在十五号之前完成。<bookmark mark='b'/>Bent Flyvbjerg 的参照类预测，"
    "先看类似的项目实际花了多久，然后才去看这个项目的细节。<bookmark mark='c'/>当日期固定时，要砍范围，而不是砍质量，并根据实际测得的吞吐量重新估算。",
"Uncertainty also has a shape over the life of a project.":
    "不确定性在项目的整个生命周期里也有一个形状。<bookmark mark='a'/>Barry Boehm，以及后来的 Steve McConnell，把它概括成一个锥形。在最初有想法的时候，最终的工作量可能是估算值的四分之一，"
    "也可能是它的四倍。等到产品定义好时，是一半到两倍；需求完备时，误差在百分之五十以内；详细设计完成时，在百分之十以内。<bookmark mark='b'/>这个锥只会随着决策真正做出而收窄，而不是随着时间流逝而收窄。"
    "一个总在推迟决策的项目，无论做多久，都停留在锥的宽口那一端。",
# ------------------------------------------------------------------ s12_profession
"Chapter eleven. The profession.":
    "第十一章：这门职业。",
"Almost every program written today is mostly other people's":
    "今天写出来的几乎每一个程序，大部分都是别人的代码，而这些代码都附带着许可证。<bookmark mark='a'/>宽松许可证，比如 MIT、BSD 和 Apache，允许任何人使用、修改和出售代码，"
    "主要要求保留许可声明。弱 copyleft（著佐权），比如 LGPL，要求对那些特定文件的修改保持开放。GPL，也就是 Richard Stallman 的 copyleft，要求任何分发衍生程序的人，"
    "都按同样的条款公开它的源代码；AGPL 则把这一点扩展到以服务形式提供的程序。<bookmark mark='b'/>这些是法律义务，构建过程会检查它们，第41部分就会这样做。"
    "<bookmark mark='c'/>这里还有一个经济上的怪现象：大半个行业都依赖的代码，往往只由几个志愿者维护。2014年在 OpenSSL 里发现 Heartbleed 漏洞时，这个为很大一部分网络提供安全保障的库，"
    "只由寥寥几个人在维护。",
"A profession has obligations beyond the code. <bookmark":
    "一门职业承担的义务，不止于代码。<bookmark mark='a'/>隐私设计：只收集某个目的所需的数据，只把它用于那个目的，用完就删除；欧盟的数据保护条例在2018年把这些原则写进了法律。"
    "<bookmark mark='b'/>无障碍：软件要能配合读屏软件使用，能只靠键盘操作，要有字幕；许多国家对此有要求，而每一位用户都会从中受益。<bookmark mark='c'/>安全：上世纪八十年代，"
    "Therac-25 放射治疗机给病人造成了严重的过量照射，起因是软件取代了早期型号里的硬件联锁，而这款软件里有一个竞态条件，正是第33部分研究过的那一类。Nancy Leveson 的调查至今仍是必读文献。"
    "<bookmark mark='d'/>ACM 的道德规范要求计算专业人士为社会作贡献、避免伤害、诚实、尊重隐私，并彻底地审查系统及其风险。这些都不是工程之外的事：隐私是一项需求，就像延迟一样；无障碍也是一项需求，"
    "就像正确性一样；而最安全的系统，出自那些假定自己的代码和其他所有代码一样都含有缺陷的设计者之手。",
"Engineering ethics is not abstract. <bookmark mark='a'/>":
    "工程伦理并不抽象。<bookmark mark='a'/>从1999年起，英国 Post Office 的 Horizon 会计系统在各个网点的柜台上显示出账目短缺，Post Office 以盗窃和做假账为由，"
    "起诉了九百多名邮政分局局长。法院推定计算机是对的。<bookmark mark='b'/>2019年，英国高等法院的一项判决认定，Horizon 存在漏洞、错误和缺陷，足以造成这样的短缺。此后，这些定罪陆续被推翻，"
    "其中一些是在被定罪的人去世之后。<bookmark mark='c'/>2018年和2019年，两架 Boeing 737 MAX 飞机坠毁，造成三百四十六人遇难，起因是飞控软件依据一个出了故障的传感器采取了行动，"
    "而关于这个系统，飞行员被告知得太少。<bookmark mark='d'/>教训正是这一部分自己的教训：证据胜过假定，诚实地评审风险，以及不要有单点故障，无论它是一个传感器，还是一个推定。",
# ------------------------------------------------------------------ s13_frontier
"Chapter twelve. Frontier: evidence, and machines that write":
    "第十二章，前沿：证据，以及会写代码的机器。",
"Software engineering is still building its evidence base.":
    "软件工程仍在建立自己的证据基础。<bookmark mark='a'/>受控实验昂贵而且规模小：几十个学生做上几个小时，就被用来代表多年工作的专业人员。<bookmark mark='b'/>挖掘软件仓库能带来规模，"
    "数以百万计的提交、评审和缺陷报告，但得到的大多是相关性。<bookmark mark='c'/>有些发现很好地经受住了考验，有些在任何代码库上几分钟就能验证。"
    "<bookmark mark='d'/>自然实验、预注册研究和重复研究正在到来，来得虽晚，就像当年在医学和心理学里一样。",
"Programs that write programs need the same scrutiny as":
    "会写程序的程序，需要和人一样接受审视。<bookmark mark='a'/>OpenAI 在2021年推出的 HumanEval，给出了一百六十四个小函数，每个都配有测试。从一个模型中采样 n 个程序，"
    "数出其中通过的 c 个，这个公式就能估算出 k 次尝试中至少有一次通过的概率。<bookmark mark='b'/>2023年的 SWE-bench 把门槛提高到 GitHub 项目里的真实问题："
    "如果人类开发者为这个问题写的测试能够通过，智能体的补丁就算修复了它。<bookmark mark='c'/>但测试是一个不完整的判定准则（oracle）。后来的审查发现，有些被接受的补丁其实是错的，"
    "还有些基准题目已经泄漏进了模型的训练数据。<bookmark mark='d'/>我们自己的测量说明了原因。我们汇编器的测试是通过的，但在它的许多稍有缺陷的版本上也照样通过，正如变异测试那一章所展示的。"
    "其中任何一个版本，作为补丁提交上去，都会被判为正确。",
"Where the field is. <bookmark mark='a'/> The oracle problem:":
    "这个领域现在走到了哪里。<bookmark mark='a'/>判定准则问题：当测试不完整时，机器怎样判断一个补丁是否正确？与其他实现做比较、编写规约、按测试能杀死多少变异体来给测试打分，这些都有帮助，"
    "但没有一种是完备的。<bookmark mark='b'/>衡量生产率：一个工具、一套流程或者一个 AI 助手，到底改变了什么？要在实际环境中测量，而不是去问人们感觉如何。<bookmark mark='c'/>可维护性："
    "一个数，能比代码规模本身更好地预测修改这段代码的代价有多高。<bookmark mark='d'/>还有不稳定的测试：根据测试的代码预测它们，并自动修复它们。<bookmark mark='e'/>这一部分的研究题，"
    "要求为测试套件设计一个分数，用来预测它所接受的补丁是否真的正确，并在我们已知正误的补丁上检验：也就是我们汇编器的那些变异体。",
"Here is a finding from that evidence base that we can":
    "这里有一个来自那个证据基础的发现，我们一分钟就能重现。<bookmark mark='a'/>训练一个三元语法模型，它根据前两个词来预测每一个词；用三十部小说中的五分之四来训练，再在剩下的五分之一上测量它的意外程度："
    "每个词大约八比特。<bookmark mark='b'/>在这个仓库里那套库的 Python 代码上，逐个词元做同样的事：四比特多一点。代码远比文章更可预测。"
    "<bookmark mark='c'/>Abram Hindle 和同事在2012年对 Java 和 C 发现了同样的现象，并把它称为软件的自然性。这正是代码补全之所以可行的原因，"
    "也是后来发展成今天那些会写代码的模型的那个观察。",
# ------------------------------------------------------------------ s14_outro
"What we built in this part. Parnas' index, built two ways,":
    "这一部分我们搭建了什么。Parnas 的索引程序，用两种方式搭建，以及要改三个模块或只改一个模块的修改。抽象类型，契约，以及一个不是长方形的正方形。把这个代码仓库量了一遍：它的分层，它的三处向上导入，"
    "它的五个环，以及它核心的稳定性。SOLID、设计模式和表达式问题。找出不稳定的测试并二分定位，一个让我们的汇编器以二十四种方式崩溃的模糊测试器，以及一个被覆盖率掩盖住的变异分数。证明了代码比文章更可预测。"
    "把技术债当作一个模型，以及很多民间说法所缺乏的证据。用于在制品的 Little 定律，康威定律，带着条件的布鲁克斯定律，以及带着长尾的估算。",
"Where this comes back. Part 41 builds version control and":
    "它们会在哪里再出现。第41部分搭建版本控制和构建系统，它们就是这一部分的依赖图，被做成了机器，它还持续地交付软件。第43部分设计服务之间的接口，以及服务背后的团队。第50部分处理故障事件，"
    "而第54部分会在证明负担得起的地方，用证明取代测试。",
"In practice. Before large changes, write a design document:":
    "在实践中。做大的修改之前，先写一份设计文档：问题、考虑过的方案，以及最终的决定；在写代码之前先评审它。说出每个模块隐藏的秘密，并让它的接口保持小巧。多写快速的测试，少写慢速的测试；修复不稳定的测试，而不是重试它们。"
    "让修改保持小规模，这样评审就快；代码风格交给机器去检查。还有，用范围来估算；时间不够时，砍范围，而不是砍质量。",
"Six problems, with full solutions in the part's notes. Pause":
    "六道习题，完整解答在这一部分的笔记里。任何一道都可以暂停来看。第五道是动手题：编写测试，杀死那十个存活的变异体，它们所在的代码行，我们的测试已经运行到了；然后测量新的分数。最后一道标着星号，是研究题："
    "为测试套件设计一个分数，用来预测它所接受的补丁是否真的正确。",
"The books and papers this part follows are on screen and in":
    "这一部分所依据的书和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
