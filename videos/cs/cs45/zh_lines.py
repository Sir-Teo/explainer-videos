"""Chinese narration for cs45: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第45部分：云"

CHAPTERS = {
    "Hook": "计算成为公用事业",
    "Warehouse": "1. 仓库级计算机",
    "Microvm": "2. 缩小了的虚拟机",
    "Containers": "3. 容器",
    "Orchestration": "4. 编排与调和",
    "Packing": "5. 调度即装箱",
    "Autoscale": "6. 自动伸缩即控制",
    "Serverless": "7. 无服务器",
    "Storage": "8. 对象存储与十一个九",
    "Network": "9. 云网络",
    "Iac": "10. 基础设施即代码",
    "Tenancy": "11. 邻居、区域与故障域",
    "Bill": "12. 成本、碳排放，以及那项任务的账单",
    "Frontier": "13. 前沿：调度、隔离与能耗",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Next time, Part 46: logs, streams and warehouses.":
        "下一次，第46部分：日志、流与数据仓库。<bookmark mark='a'/>每家公司的数据最终都会进入一份只追加的日志和一个按列存储的仓库，<bookmark mark='b'/>中间有流处理器在不停地算出答案，<bookmark mark='c'/>难的是时间：<bookmark mark='d'/>事件会迟到、乱序，还会来不止一次。<bookmark mark='e'/>Job 变成了一份实时的前二十名，数据来自小说的词流。",
    "You must not miss this train. So you set two alarm clocks, because surely they won't both fail.":
        "这趟火车绝不能误。于是你定了两个闹钟，总不至于两个都坏。<bookmark mark='a'/>你把它们都插在床边。夜里停电了，你醒来已经十点。<bookmark mark='b'/>两个闹钟同时坏掉的机会，你是算过的。<bookmark mark='c'/>可它们共用一个插座，这一点你没算进去。一些非常大的公司也漏掉过。",
    "A single bus ticket costs four pounds, and a pass for the month costs eighty.":
        "一张单程公交票四镑，一张月票八十镑。<bookmark mark='a'/>哪个便宜？要看你多久坐一次。二十趟，正好打平。<bookmark mark='b'/>还有第三种票。它很便宜，可司机随时可能在哪一站请你下车。<bookmark mark='c'/>要是不赶时间，你也许会买。计算机正是按这三种方式卖的。",
    "The walls of your flat are thin. When the neighbour plays the drums, you can't work.":
        "你家公寓的墙很薄。邻居打鼓时，你就没法干活。<bookmark mark='a'/>邻居出门了，你也知道。你从没监视过谁，只是没法不听见。<bookmark mark='b'/>而整栋楼停电时，你们俩一起摸黑。<bookmark mark='c'/>云里的程序也有这样的邻居，而且看不见他们是谁。",
    "Backstage there's a table for the props, with the outline of each one drawn on it. The cup goes here, the crown there.":
        "后台有一张放道具的桌子，每件道具的轮廓都画在桌面上。杯子放这儿，王冠放那儿。<bookmark mark='a'/>每次开演前都有人来看一眼。空着的轮廓说明少了东西。<bookmark mark='b'/>没有轮廓的东西，就不该在那里。<bookmark mark='c'/>要是能给满满一栋楼的计算机也画上这样的轮廓呢？",
    "Two companies share one tower, and each has a room five. A letter comes for room five. Which one?":
        "两家公司合用一座大楼，各有一间五号房。来了一封寄给五号房的信。是哪一间？<bookmark mark='a'/>门房把它装进一个更大的信封，在上面写好公司和楼层。<bookmark mark='b'/>到了楼上，有人拆掉外面那层，信原样送到。<bookmark mark='c'/>两家公司谁也不会知道，对方也有一间五号房。",
    "You have one photo of your great-grandmother, and you never want to lose it. So you make a copy, and keep both in the same drawer.":
        "你有一张曾祖母的照片，永远也不想弄丢。于是你复印了一张，把两张放进同一个抽屉。<bookmark mark='a'/>然后着火了。<bookmark mark='b'/>下一回，一张给姐姐，一张给住在海边的朋友。现在得三座房子在同一个星期里烧掉才行。<bookmark mark='c'/>这有多不可能？替全世界保管照片的人，需要一个数字。",
    "You could buy a car. It stands outside all night, and you pay for it while you sleep.":
        "你可以买辆车。它整夜停在门外，你睡着的时候也在为它花钱。<bookmark mark='a'/>也可以坐出租车，只付这一程的钱。<bookmark mark='b'/>一周两次，出租车胜出。一天二十次，就不行了。<bookmark mark='c'/>而有时候，你得在雨里站十分钟才等到一辆。这样租一台计算机，这三样你全都会碰上。",
    "You're in a strange hotel, and the shower is cold. You turn the tap. Nothing happens, so you turn it further.":
        "你住在一家陌生的旅馆，淋浴是冷的。你拧了拧龙头，没动静，于是再拧大一点。<bookmark mark='a'/>十秒后，水烫得要命。你跳开，一把拧回去。<bookmark mark='b'/>十秒后，又成了冰水。<bookmark mark='c'/>龙头没问题。麻烦就在那十秒。一台负责增减计算机的机器，也站在同样的淋浴下面。",
    "Six bags, one car, and the last one won't go in.":
        "六个包，一辆车，最后一个怎么也塞不进去。<bookmark mark='a'/>于是你全拿出来，先放最大的。然后是帐篷。再把鞋子塞进缝里。<bookmark mark='b'/>同样的包，同样的车，这回关上了。<bookmark mark='c'/>有家公司正在用几千辆车做这件事，每多开一辆都得付钱。",
    "You don't tell your heating when to switch on. You set it to twenty degrees, and go out.":
        "你不会告诉暖气几点该开。你把它调到二十度，就出门了。<bookmark mark='a'/>有人忘了关窗，它就开了。太阳出来，它又停了。<bookmark mark='b'/>它不知道什么窗户和太阳。它只知道二十度，还有现在是多少度。<bookmark mark='c'/>你能不能也这样照看一万台机器？",
    "In April 1956 a ship left Newark with fifty-eight big metal boxes on its deck.":
        "1956年4月，一艘船离开纽瓦克，甲板上放着五十八个大铁箱。<bookmark mark='a'/>在那之前，每一袋、每一桶都要靠人搬上船，一艘船可能在港口停上好几天。<bookmark mark='b'/>现在，起重机一次吊一箱，谁也不用知道里面是什么。<bookmark mark='c'/>同一个箱子，装得上船、卡车和火车。程序员把这个主意拿了过来，连名字也一起。",
    "In an old western, the town has a bank, a saloon and a jail. Walk round the back, and there's nothing but planks.":
        "老西部片里，小镇上有银行、酒馆和监狱。绕到背后一看，只有木板。<bookmark mark='a'/>剧组只搭了镜头拍得到的部分。<bookmark mark='b'/>程序也同样好骗。给它一个举动像磁盘的东西，它就相信那是磁盘。<bookmark mark='c'/>那么，一台计算机最少要搭出多少来？",
    "Work your laptop hard, and it gets warm on your knees.":
        "让笔记本电脑使劲干活，它在你腿上就会发热。<bookmark mark='a'/>现在把五万台放进一座大厅。得有人日夜不停地把热量送出去。<bookmark mark='b'/>你的笔记本也许几年才坏一次。在这里，午饭前就会有东西坏掉。<bookmark mark='c'/>所以，它已经不算是一间装满计算机的屋子了。那它是什么？",
    "In practice. Write down the state you want, let controllers get you there, and never fix production by hand. Size containers from measurements, and pack them by every resource, not just processor time. Scale gently, quickly up and slowly down. Spread copies across zones and racks, and test restoring your data, not just backing it up. Put an owner's name on everything, run batch work on spot machines with checkpoints, and watch what it costs to move data out.":
        "在实践中。写下你想要的状态，让控制器带你到那里，绝不手工修补生产环境。根据测量来定容器的大小，按每一种资源来装箱，不只看处理器时间。伸缩要温和，扩得快，缩得慢。把副本分散到不同的可用区和机架，不光要备份数据，还要测试恢复。给每样东西写上负责人的名字，把批处理放在带检查点的竞价机器上，并盯紧把数据搬出去的费用。",
    "What we built. Control loops that compare what should be with what is, and close the gap, even when messages are lost. Scheduling as bin packing: NP-hard, and nearly solved by putting the big things first. Autoscalers as showers with a slow tap, and Erlang's formula for how many servers a queue needs. Durability derived from a chain of failures and repairs, and the shared plug that spoils the sum. And a bill for everything. One idea runs through it: the cloud is this whole series at the size of a building, with a price on every decision.":
        "我们造了些什么。控制循环，把应有的和现有的作比较，再补上差距，哪怕丢了消息。把调度当作装箱：NP 难，而先放大件就几乎解决了。自动伸缩就像龙头迟钝的淋浴，还有 Erlang 的公式，说明一条队需要多少台服务器。从一连串故障与修复推导出的持久性，以及让算式落空的那个共用插座。还有一切的账单。贯穿其中的是一个想法：云就是整个系列放大到一栋楼的尺寸，每个决定都标了价。",
    "Clouds are built around things that fail together.":
        "云是围绕“会一起坏掉的东西”来建的。<bookmark mark='a'/>一个区域是一座都市圈，里面有几个可用区。亚马逊说，它的可用区是各自独立的建筑，有自己的供电和网络，相隔许多公里，但彼此在一百公里以内。远到不会一起坏，又近到能让副本保持同步。<bookmark mark='b'/>每一层都叫一个故障域。<bookmark mark='c'/>主机会丢一块磁盘，或者崩溃。<bookmark mark='d'/>机架共用一路供电和一台交换机。<bookmark mark='e'/>可用区可能断电，或者失去冷却。<bookmark mark='f'/>而在2017年2月，一条敲错的命令让北弗吉尼亚的亚马逊 S3 停了大约四个小时。",
    "But in what order? <bookmark mark='a'/> The code already says that too. The service uses the subnet, the database and the queue. The database lives in the subnet, and the subnet in the network. That's a graph with no loops. <bookmark mark='b'/> Part 18's topological order makes sure that nothing is made before what it needs. First the database grows, then the queue appears, and then the service, which uses both. Destroying goes the other way, and our planner leaves it until the end, so the old cache goes last. <bookmark mark='c'/> The database and the queue don't need each other, so they can be done at the same time. It's Part 41's build system again, with machines where the files were.":
        "可是按什么顺序？<bookmark mark='a'/>代码其实也已经说了。服务用到子网、数据库和队列。数据库在子网里，子网在网络里。这是一张没有环的图。<bookmark mark='b'/>第18部分的拓扑排序保证，没有哪样东西会先于它所需要的东西被创建。先是数据库变大，然后队列出现，最后是两者都要用的服务。销毁的方向相反，我们的计划器把它留到最后，所以旧缓存最后才走。<bookmark mark='c'/>数据库和队列互不需要，所以可以同时进行。这又是第41部分的构建系统，只是文件换成了机器。",
    "How does a tool turn that file into a cloud? It compares two lists.":
        "工具怎样把那个文件变成一片云？它比较两份清单。<bookmark mark='a'/>一份是现有的东西。Terraform 用一个文件记着自己造过的一切，并和云核对。另一份是代码要的东西。<bookmark mark='b'/>现在按名字配对。网络和子网一致，就不去动它们。数据库太小，于是修改。队列和服务还没有，于是创建。旧缓存已经没人要了，于是销毁。<bookmark mark='c'/>这就是计划：新增两个，修改一个，销毁一个。动手之前有人来读它，而数据库旁边出现“销毁”两个字，正是他们要找的。",
    "And now the line on the bill that surprises people.":
        "现在来看账单上最让人吃惊的一行。<bookmark mark='a'/>把数据搬进云是免费的。搬出来，按亚马逊2024年的标价，每 GB 九美分，打折前大约每 TB 九十美元。可用区之间也要付钱。<bookmark mark='b'/>存一 GB，一个月是二点三美分。所以把一样东西送出去一次，抵得上存它将近四个月。<bookmark mark='c'/>我们的三十部小说，二十五 MB，大约要五分之一美分：对一个读者不算什么，对几百万读者就不一样了。<bookmark mark='d'/>所以数据有引力。程序搬到数据所在的地方，靠近用户的缓存省去重复下载，第48部分会讲到，而离开的代价，也是客户留下来的原因之一。",
    "With an envelope inside an envelope, Part 36's encapsulation.":
        "靠的是信封套信封，也就是第36部分的封装。<bookmark mark='a'/>一台机器发出一个普通的数据包，从 10.0.1.5 到 10.0.2.7。真正的网络根本不知道那是哪儿。<bookmark mark='b'/>但宿主机的虚拟交换机可以查到：对这个租户来说，它在另外那台宿主机上。<bookmark mark='c'/>于是它把数据包装进一个新的数据包，写上那台宿主机的地址，再加一小段写明租户网络的头。在2014年的 VXLAN 里，这个头有八个字节，其中二十四位是编号，够大约一千六百万个网络用。<bookmark mark='d'/>另一头的宿主机把它拆开，再交过去。包装大约多出五十个字节，所以这类网络允许的数据包往往略小一点。<bookmark mark='e'/>谁住在哪儿的那张表，由第四章那样的控制器来保持正确。亚马逊在自己的网卡上做包装，谷歌则在每台宿主机上用软件来做。",
    "Everybody in the building wants what looks like their own private network.":
        "楼里的每个人都想要一个看起来属于自己的私有网络。<bookmark mark='a'/>虚拟私有云就给你一个。你挑一段地址，这里是 10.0.0.0/16，再切成子网，每个可用区一个。<bookmark mark='b'/>路由表说明数据包往哪儿走：范围之内的留在本地，其余的都去通往互联网的网关。<bookmark mark='c'/>安全组是每台机器虚拟网卡上的防火墙。你允许了提问，回答就可以进来。<bookmark mark='d'/>而这些线路一条也不存在。两个租户可以都选 10.0.1.5，就在同一个物理网络上，却永远看不到对方的数据包。怎么做到的？",
    "How many instances do you need?":
        "你需要多少个实例？<bookmark mark='a'/>第31部分的 John Little 定律说：请求多久来一个，乘以每个待多久。<bookmark mark='b'/>每秒二十六个请求，每个十分之一秒，平均是两三个，突发时更多。<bookmark mark='c'/>每秒一千个，就是一百个实例。<bookmark mark='d'/>有个上限。亚马逊默认每个账户在每个区域同时最多一千个，所以这样的函数大约到每秒一万个请求就封顶，其余的被挡回去，待会儿再试。而且一次运行不能超过十五分钟。<bookmark mark='e'/>但最先撑不住的往往在函数后面：一千个实例，各开一条连接，能淹没一个只准备接待几十条的数据库。",
    "The catch is the first ride.":
        "麻烦在于第一程。<bookmark mark='a'/>要是没有热着的实例，平台就得启动一台微型虚拟机，启动语言运行时，再加载函数要用的库。这就是冷启动，可能比请求本身久得多。<bookmark mark='b'/>所以平台会让实例在用过之后再活一阵。留的时间短，这十二个请求里有六个是冷启动。<bookmark mark='c'/>留得久一点，就只有两个，可内存几乎整整一小时都闲着，总得有人付钱。<bookmark mark='d'/>2020年，Shahrad 和同事研究了 Azure Functions。有些应用被调用的次数比别的多出好多个数量级，所以没有哪个等待时间适合所有应用，他们的策略为每个应用分别学一个。你也可以花钱让实例一直热着，或者从快照恢复。",
    "In 2014 Amazon launched Lambda, and a new kind of deal.":
        "2014年，亚马逊推出了 Lambda，也推出了一种新的交易方式。<bookmark mark='a'/>你根本不租机器。你交出一个函数，说明什么会触发它：一个网页请求、一个新文件、队列里的一条消息，或者一个定时器。<bookmark mark='b'/>每一次，平台找到或启动一个实例，运行你的函数，按毫秒收费。<bookmark mark='c'/>没有事情发生时，什么也不运行，你一分钱也不付。它能缩到零。<bookmark mark='d'/>但实例随时可能消失。所以凡是要留下来的都得放进存储，函数之间也靠它来交谈。2019年，伯克利的 Jonas 和同事列出了这些局限，同时预言这种方式仍会主导云计算。",
    "How hard is it? Remember partition, from Part 26: can you split some numbers into two halves with the same sum?":
        "这有多难？还记得第26部分的划分问题吧：能不能把一些数分成和相等的两半？<bookmark mark='a'/>把每个数除以总和的一半，再问它们能不能放进两个箱子。三、一、一、二、二、一共是十。三加一加一是五，二加二加一也是五。<bookmark mark='b'/>三、三、三、一也是十，可怎么也凑不出五，所以需要第三个箱子。<bookmark mark='c'/>所以，一个快速的装箱方法也就能解决划分问题，装箱是 NP 难的。连分辨两个箱子还是三个都很难。除非 P 等于 NP，没有哪种快速方法能保证比最优的一点五倍更好。",
    "All of this hangs on one safe record of what you want.":
        "这一切都系于一份可靠的记录，写着你想要什么。<bookmark mark='a'/>你把它交给 API 服务器，只有它和存储打交道。它把一切都存进 etcd，一个用第38部分的 Raft 复制的键值存储。每次写入都要多数同意，所以三个成员能承受一次故障，五个能承受两次。<bookmark mark='b'/>控制器和节点代理之间从不对话。各自盯着 API 服务器上归自己管的东西。<bookmark mark='c'/>每个对象都有版本号，根据旧版本作出的修改会被拒绝。<bookmark mark='d'/>连调度器也只是又一个控制器。它寻找还没有机器的 pod，给每个安排一台。怎么选，是下一章的事。",
    "A control group turns a limit into a sum.":
        "控制组把限制变成一道算术题。<bookmark mark='a'/>这一组每十万微秒里可以用五万微秒的处理器时间：半个处理器。<bookmark mark='b'/>忙碌的进程跑五十毫秒，然后被停下，直到下一个周期。<bookmark mark='c'/>正好这时到来的请求就得等，而从容器里面谁也看不出原因。限制就这样变成了第39部分说的慢尾巴。<bookmark mark='d'/>内存更不留情。这一组可以有二百五十六 MiB。要是它还要更多，而内核又腾不出来，组里就会有进程被杀掉，再由第四章的编排器重新启动。<bookmark mark='e'/>同样的这些文件还限制进程的数量，以及使用磁盘的速度。",
    "Why give one small function a whole virtual machine?":
        "为什么要给一个小小的函数一整台虚拟机？<bookmark mark='a'/>Lambda 刚推出时，用虚拟化隔开客户，用容器隔开同一客户的函数。所以每个客户都得有自己的虚拟机。<bookmark mark='b'/>有了 Firecracker，每个函数都有自己的微型虚拟机，陌生人可以安全地共用一台宿主机，紧紧挨在一起。<bookmark mark='c'/>而且墙后还有墙。逃出函数的代码还得攻破客户机的内核。然后得攻破 KVM，或者那一小组设备。再然后，它也只是到了 Firecracker 进程里，而这个进程被一个狱卒关在空的文件树里，有自己的命名空间和控制组，只许用少数几个系统调用。",
    "All that pretending is a lot of code.":
        "这么多假装，要写很多代码。<bookmark mark='a'/>通用的监控器几乎可以扮演任何一台 PC：固件、PCI 总线、显卡、USB、声音、磁盘、网卡，甚至软驱。而每一样都要读取恶意客户机可以随意设定的值。<bookmark mark='b'/>2015年，QEMU 假装的软驱里有个叫 VENOM 的漏洞，让客户机能逃到宿主机上，而那些服务器从来没见过软盘。<bookmark mark='c'/>亚马逊的 Firecracker 2018年开源，2020年由 Alexandru Agache 和同事撰文介绍，它只留五种设备：一块网卡、一块磁盘、一个通往宿主机的套接字、一个串行控制台，还有一丁点键盘控制器，只用来关机。它脱胎于谷歌的 crosvm，用 Rust 写成。",
    "Now follow the electricity.":
        "现在跟着电走。<bookmark mark='a'/>它从电网进来，经过变压器、不间断电源、配电单元、机架，再到每台服务器自己的电源。每一步都有一点变成热量。<bookmark mark='b'/>要是电网断了，电池会撑住启动柴油发电机所需的几秒钟。<bookmark mark='c'/>大楼按固定的瓦数设计，多了不行，所以最先用完的是电力，不是空间。<bookmark mark='d'/>不过，几千台服务器几乎从不同时达到峰值。Xiaobo Fan、Wolf-Dietrich Weber 和 Luiz Barroso 在2007年测量过。所以运营者装的服务器比额定值允许的多，总量快到头时再压一压。",
    "In 2009 Luiz Barroso and Urs Hölzle gave the modern datacentre a name: a warehouse-scale computer.":
        "2009年，Luiz Barroso 和 Urs Hölzle 给现代数据中心起了个名字：仓库级计算机。<bookmark mark='a'/>这栋楼就是计算机。它有几万台服务器，只有一个主人，运行着几个非常大的服务。<bookmark mark='b'/>它由机架搭成。每个机架装几十台服务器，共用一台交换机和一路供电，机架排成长长的一列。<bookmark mark='c'/>每两列面对面。冷风从它们正面之间吹进来，服务器的风扇把它抽过去，热风从背后出来，进入单独的通道，再送去冷却。",
    "Your photos are in the cloud. So where are they?":
        "你的照片在云端。那它们到底在哪儿？<bookmark mark='a'/>在一栋楼里。它有好几个足球场那么大，几乎没有窗户，用电量抵得上一座小镇。<bookmark mark='b'/>它们在里面几千个铁柜子中的一个，某台机器，某块硬盘上，别处还有副本，以防那块硬盘今晚坏掉。<bookmark mark='c'/>那栋楼是别人的，你只租了薄薄的一片。<bookmark mark='d'/>怎样把这样一栋楼分给几百万个陌生人，让每个人都觉得只有自己？",
    # ------------------------------------------------------------------ s01_hook
    "In 1961, at a celebration of MIT's centennial, John McCarthy":
        "1961年，在麻省理工学院百年校庆的一次活动上，约翰·麦卡锡（John McCarthy）预言，计算也许有一天会像电话系统一样，被组织成一种公用事业。<bookmark mark='a'/>先到来的是分时："
        "许多终端共用一台大型机。接着是几十年里，公司自己购买服务器，或者在别人的楼里租一块地方来放它们。<bookmark mark='b'/>2006年，亚马逊开始按“吉字节·月”出售存储，这就是 S3；"
        "又按小时出售计算机，这就是 EC2。<bookmark mark='c'/>今天，一台计算机可以按秒租用，一个函数可以按请求计费。",
    "Under the word cloud is a physical hierarchy. <bookmark":
        "在“云”这个词的下面，是一套实体的层级。<bookmark mark='a'/>一个区域是相隔一段距离的几栋建筑。一栋建筑耗电几十兆瓦，容纳几万台服务器。一个机架容纳其中几十台，它们共用一台交换机和一路供电。"
        "<bookmark mark='b'/>一台服务器被切分成若干虚拟机，一台虚拟机里运行着容器，而容器就是四周砌了墙的进程。<bookmark mark='c'/>每一层都是一个调度问题，也是一个故障域，"
        "这一部分会一路向下，穿过所有这些层。",
    'f"And the Job gets a price. <bookmark mark=':
        "那项任务也有了价格。<bookmark mark='a'/>在渲染这个视频的机器上，用一个核数完我们那三十部小说的词，要{j['seconds']:.1f}秒。"
        "<bookmark mark='b'/>按亚马逊的标价租一台服务器，按秒计费、最少计一分钟，这大约要{100 * b['ec2']:.2f}美分。按典型的竞价实例折扣，大约是它的三分之一。把它拆给十六个函数、"
        "按吉字节秒计费，大约要千分之三美分。<bookmark mark='c'/>这些价格是某一个区域的标价，注明了日期，而且漏掉了一些东西。但重点在于形状：在云里，这个系列中的每一个设计决策都附带着一张账单。",
    "This is Part 45 of Computer Science, Built, and the start of":
        "这是计算机科学，从零搭建，第45部分，也是第九幕“大规模系统”的开始。<bookmark mark='a'/>我们会打开仓库级计算机和它的电费账单；把虚拟机缩小成微型虚拟机，把进程缩小成容器；"
        "看控制回路如何把现状调和成应有的样子；把容器装进机器，这是一个 NP 难问题；把服务的伸缩当作一个反馈控制器来做；推导出存储那著名的十一个九的持久性从何而来；最后给这一切定价。",
    # ------------------------------------------------------------------ s02_warehouse
    "Chapter one. The warehouse-scale computer.":
        "第一章：仓库级计算机。",
    "In 2009 Luiz Barroso and Urs Hölzle gave the modern":
        "2009年，Luiz Barroso 和 Urs Hölzle 给现代数据中心起了名字：仓库级计算机。<bookmark mark='a'/>整栋建筑就是一台计算机：几万台服务器，一个所有者，"
        "几个非常大的服务被当作一个整体来编程。<bookmark mark='b'/>它的单元是机架，也就是一台交换机下的几十台服务器，共用一路供电；机架排成长长的一列又一列。"
        "<bookmark mark='c'/>这些列两两相对。冷空气被送进它们正面之间的通道；服务器的风扇把冷气抽过机身，热空气从背面排出，进入一条单独封闭的通道，再被送回制冷设备。",
    "Under the floor plan is a power plan. <bookmark mark='a'/>":
        "平面图之下，是一张供电图。<bookmark mark='a'/>来自电网的电先由变压器降压，然后依次经过不间断电源、配电单元、机架，以及每台服务器自己的电源。每一次转换都会以热的形式损失一点。"
        "<bookmark mark='b'/>如果电网断电，电池会撑住负载几秒钟，直到柴油发电机启动。<bookmark mark='c'/>一栋建筑是按固定的功率设计的，它的变压器、发电机和制冷都随这个功率而定，"
        "所以稀缺的资源是瓦特，而不是占地面积。<bookmark mark='d'/>而且，正如 Xiaobo Fan、Wolf-Dietrich Weber 和 Luiz Barroso 在2007年测得的那样，"
        "几千台服务器几乎从不同时达到峰值，所以运营者安装的服务器比额定值允许的更多，并在总功率太接近上限时给功率封顶。",
    'f"Power also explains a quieter waste. <bookmark':
        "电力还解释了一种更不显眼的浪费。<bookmark mark='a'/>2007年，Barroso 和 Hölzle 观察到，服务器大部分时间的忙碌程度在10%到50%之间，"
        "可一台空闲的服务器却要消耗大约一半的峰值功率。<bookmark mark='b'/>把它画成一条直线：从空闲时的一半功率，到满负荷时的全部功率。在30%的忙碌程度下，这台服务器消耗峰值功率的{p:.0f}%，"
        "而每瓦特完成的工作还不到满负荷时的一半。<bookmark mark='c'/>他们的补救办法是能耗比例性：让功率随负载一起下降，就像那条虚线。服务器已经有所改进，但空闲仍然远不是免费的。",
    "The building has an overhead too. <bookmark mark='a'/> Power":
        "这栋建筑本身也有开销。<bookmark mark='a'/>电源使用效率，由 The Green Grid 在2007年定义，是进入建筑的功率除以到达计算设备的功率；1 就是完美。"
        "<bookmark mark='b'/>Uptime Institute 的调查显示，行业平均值在2007年约为2.5，在2023年约为1.6。<bookmark mark='c'/>谷歌报告，"
        "它的整个机群在2023年是1.1。<bookmark mark='d'/>在2.5时，60%的电从来没有到达计算机；在1.1时，是9%。但这个比值衡量的是建筑，而不是工作：一台空闲的服务器，放在高效的建筑里，"
        "也照样是空闲的。",
    "At this scale, failure stops being an event and becomes a":
        "到了这个规模，故障不再是一个事件，而变成了一个速率。<bookmark mark='a'/>这里是五十个机架里的两千台服务器，每台平均三年出一次故障，这是为了画图所作的假设：差不多每天两次故障。看一个月过去；"
        "每台红色服务器周围的软件早已继续往前走了。<bookmark mark='b'/>故障也会成群出现。一个机架的交换机或供电出故障时，全部四十台服务器同时消失；一个配电单元、一个制冷区、一栋建筑也是如此。"
        "<bookmark mark='c'/>这些层层嵌套的故障域，决定了副本可以放在哪里。<bookmark mark='d'/>第34部分见过每年要更换2%到4%的磁盘，第39部分见过一个集群的第一年。"
        "所以恢复是事先设计进去的：第八章把存储分散到各个故障域，第十一章把服务分散到各个可用区。",
    # ------------------------------------------------------------------ s03_microvm
    "Chapter two. Virtual machines, shrunk.":
        "第二章：缩小了的虚拟机。",
    "Part 32 built a hypervisor by trap and emulate. On Linux":
        "第32部分用陷入并模拟搭建了一个虚拟机监控器。今天在 Linux 上，这项工作被一分为二。<bookmark mark='a'/>KVM 从2007年起就在内核里，它使用处理器的虚拟化模式："
        "客户机的代码直接在处理器上运行，只有它的退出才会来到内核。<bookmark mark='b'/>客户机期望一台机器具备的其他一切，磁盘、网卡、时钟、固件，都由一个普通的用户进程假装出来，"
        "这就是虚拟机监视程序（VMM）；经典的一个是 QEMU，由 Fabrice Bellard 在2003年开始编写。<bookmark mark='c'/>当客户机碰到一个设备时，它退出到 KVM，"
        "KVM 把这次访问交给监视程序，监视程序模拟这个设备，再让客户机继续运行。",
    "That monitor is where the weight is. <bookmark mark='a'/> A":
        "分量就在这个监视程序里。<bookmark mark='a'/>一个通用的监视程序几乎可以假装成任何一台 PC：固件、PCI 总线、显卡、USB、声卡、许多种磁盘控制器和网卡，甚至软盘驱动器。"
        "每一样都是一段代码，读取的值由一个怀有敌意的客户机控制。<bookmark mark='b'/>2015年，一个叫 VENOM 的漏洞，藏在 QEMU 模拟的软盘控制器里，让客户机突破到了主机上，"
        "而这些服务器从来没见过软盘。<bookmark mark='c'/>亚马逊的 Firecracker，2018年开源，Alexandru Agache 和同事在2020年描述了它，它只保留五种设备："
        "一块 virtio 网卡和一块 virtio 磁盘、一个通往主机的套接字、一个串行控制台，以及一小块键盘控制器，只用来关机。它起步于谷歌的 crosvm，用 Rust 编写。",
    "<bookmark mark='a'/> A general-purpose virtual machine runs":
        "<bookmark mark='a'/>一台通用的虚拟机要运行固件、引导加载程序、一个探测整台 PC 硬件的内核，以及一个 init 系统，要花好几秒。<bookmark mark='b'/>在这个尺度上，"
        "一台微型虚拟机只是细细的一条。<bookmark mark='c'/>把它放大：监视程序把内核直接装进内存，没有固件；内核找到少数几个 virtio 设备；一个最小的 init 启动用户的代码。"
        "Firecracker 项目报告说，到运行用户代码最快只要125毫秒，每台的内存开销不到5 MiB，一台主机上每秒最多能新建150台微型虚拟机。<bookmark mark='d'/>还能更快：从2022年起，"
        "Lambda 的 SnapStart 干脆跳过启动，直接恢复一台早先启动好的机器的快照。",
    "Why give a function a whole virtual machine? <bookmark":
        "为什么要给一个函数一整台虚拟机？<bookmark mark='a'/>Lambda 刚推出时，用虚拟化把客户彼此隔离，用容器把同一个客户的各个函数彼此隔离，所以每个客户都需要自己专属的虚拟机。"
        "<bookmark mark='b'/>有了 Firecracker，每个函数都有自己的微型虚拟机，不同客户的函数可以安全地共用一台主机，紧密地装在一起，这是第五章的装箱问题。"
        "<bookmark mark='c'/>墙是一层套一层的。逃出函数的代码还得攻破客户机内核；然后是 KVM 或那个小小的设备模型；然后是 Firecracker 进程本身，它由一个 jailer 启动，"
        "待在一棵空的文件树里，有自己的命名空间和控制组，外面还有一个过滤器，只放行它需要的那几个系统调用。",
    "Isolation comes in grades. <bookmark mark='a'/> A process":
        "隔离分成不同的等级。<bookmark mark='a'/>一个进程与它的邻居共享一切。一个容器，正如第32部分所展示的，共享一个内核，以及它大约450个系统调用。谷歌2018年的 gVisor，"
        "用用户空间里的第二个内核来回应这些调用。一台微型虚拟机只共享 KVM 和一个小小的设备模型；2017年的 Kata Containers 就把容器放在微型虚拟机里运行。一台完整的虚拟机要假装成一整台 PC。"
        "<bookmark mark='b'/>每向右一步，都用启动时间和内存，换来更坚固的墙。<bookmark mark='c'/>接下来，我们打开容器。",
    # ------------------------------------------------------------------ s04_containers
    "Chapter three. Containers.":
        "第三章：容器。",
    "Part 32 took a container apart. <bookmark mark='a'/> It is a":
        "第32部分拆开过一个容器。<bookmark mark='a'/>它是同一个内核上的一组普通进程。命名空间决定它们能看到什么：它们自己的进程号，所以第一个就是1号；它们自己的主机名、网络接口和文件树。"
        "<bookmark mark='b'/>在外面，主机看到的同一个进程是4242号。<bookmark mark='c'/>控制组决定这些进程能用多少，而一个镜像提供它们运行的文件。",
    "Control groups turn limits into arithmetic. <bookmark":
        "控制组把限制变成了算术。<bookmark mark='a'/>这个组在每100000微秒的周期里，可以使用50000微秒的处理器时间：也就是半个处理器。"
        "<bookmark mark='b'/>里面一个繁忙的进程运行50毫秒，然后调度器让它停下，直到下一个周期开始。<bookmark mark='c'/>恰好在这时到来的请求只能等待，而在容器里面看不出任何原因："
        "一个限制变成了尾延迟，就像第39部分那样。<bookmark mark='d'/>内存更严厉。这个组最多可以占用256 MiB。当它需要更多、而内核又回收不出足够的内存时，内存不足杀手（OOM killer）"
        "就会结束组里的一个进程，然后第四章的编排器把它重新启动。<bookmark mark='e'/>同样那些文件，还能限制进程的数量和磁盘读写的速率。",
    "The files come from an image, and an image is content-addressed,":
        "这些文件来自一个镜像，而镜像是内容寻址的，就像第41部分的 git 对象。<bookmark mark='a'/>Dockerfile 里每个写入文件的步骤都会产生一层：一个归档，恰好装着它新增或改动的东西，"
        "以它字节的 SHA-256 哈希命名。<bookmark mark='b'/>一份清单（manifest）按顺序列出各层的名字，而镜像以清单的哈希命名，所以一个名字就为每一个字节作了担保：又是一棵默克尔树。"
        "<bookmark mark='c'/>改动应用程序的一行，再重新构建。只有最后一层有新内容，所以只有它和清单得到新名字；下面那些层都来自构建缓存。"
        "<bookmark mark='d'/>这就是为什么 Dockerfile 最后才复制代码：一个步骤只有在它的输入改变时才会重新运行，就像第41部分的构建图那样。",
    "How do the layers become one file tree? <bookmark mark='a'/>":
        "这些层怎样变成一棵文件树？<bookmark mark='a'/>Linux 的 overlay 文件系统，2014年合入内核，把它们叠在一起，容器看到的是它们的并集。两层里有同一个路径时，上面那层胜出。"
        "<bookmark mark='b'/>读一个文件，会一路往下，落到拥有它的最高那一层。<bookmark mark='c'/>最上面，是每个容器各自的一个可写层。第一次写一个文件时，会先把它从下面复制上来，"
        "再修改这份副本：这是第32部分的写时复制，用在了文件上。<bookmark mark='d'/>删除一个文件改不了只读层，所以上层记下一个 whiteout 标记，把它遮住。"
        "<bookmark mark='e'/>同一个镜像起的一百个容器，在磁盘上和页缓存里共享这些只读层，每个容器只为自己写入的东西付出代价。",
    "Content addressing pays again when images move. <bookmark":
        "镜像移动的时候，内容寻址又一次带来回报。<bookmark mark='a'/>镜像仓库把每个数据块（blob）按它的哈希只存一次，而一个镜像只是一份指向这些数据块的清单。我们的镜像共享下面那些层。"
        "<bookmark mark='b'/>一台已经运行过版本1的机器，拉取版本2时，先取回清单，比较名字，然后只下载它缺的那一层，并像第41部分的存储那样，用哈希来校验它。"
        "<bookmark mark='c'/>2015年，Docker 和其他公司成立了开放容器倡议（Open Container Initiative），它把镜像格式和运行时都标准化了，所以用一种工具构建的镜像，"
        "可以在任何合规的运行时下运行，比如 runc。下一章里的每个编排器都从这里出发：拉取，解包，然后启动一个带墙的进程。",
    # ------------------------------------------------------------------ s05_orchestration
    "Chapter four. Orchestration and reconciliation.":
        "第四章：编排与调和。",
    "Google ran its services on a cluster manager called Borg for":
        "谷歌在一个叫 Borg 的集群管理器上运行它的服务十多年之后，Abhishek Verma 和他的同事才在2015年描述了它。"
        "<bookmark mark='a'/>一个 Borg 单元是一组作为整体来管理的机器，中位数的单元大约有一万台。一个 Borgmaster 复制五份，用 Paxos 保持一致，它决定任务在哪里运行；"
        "每台机器上有一个代理，叫 Borglet，负责启动任务并回报情况。<bookmark mark='b'/>Kubernetes 由谷歌在2014年开源，构建它的人曾经参与过 Borg，"
        "它的组件几乎一一对应着 Borg 的组件：一个 pod 就是一个任务，一个 kubelet 就是一个 Borglet。",
    "The idea that makes this work is to say what you want, not":
        "让这一切行得通的想法是：说出你想要什么，而不是怎样得到它。<bookmark mark='a'/>一个命令式的脚本说：在3号机器上启动 Web 服务器，然后是7号，然后是2号。如果7号机器中途死掉，"
        "脚本就无从知道世界处于什么状态。<bookmark mark='b'/>一份声明式的规约只说：这个镜像应该有5个副本。<bookmark mark='c'/>系统存下这个目标，观察正在运行的东西，"
        "然后针对两者的差异采取行动。因为写下来的是目标，而不是步骤，所以任何控制器，在任何一次崩溃之后，都能重新看一遍，算出还剩下什么要做。",
    "Each kind of object has a controller, and each controller is":
        "每一种对象都有一个控制器，而每个控制器都是同一个小小的循环。<bookmark mark='a'/>读出想要的是什么。观察实际有什么。pod 太少：启动一个。太多：停掉一个。睡一会儿，然后重复。"
        "<bookmark mark='b'/>这里有5个副本在运行，其中2个崩溃了。<bookmark mark='c'/>下一轮，循环看到想要5个、却只有3个，于是启动替代者，直到数目一致。"
        "<bookmark mark='d'/>这个循环从不问发生了什么，只问现在有什么不同。这让它是幂等的：运行两次，或者在崩溃后重启它，都没有害处。",
    "There are two ways to write a controller, and the difference":
        "控制器有两种写法，消息走丢的时候，差别就显出来了。<bookmark mark='a'/>我们模拟了5个副本，它们的 pod 每次崩溃两个，分别在第12步和第25步。边沿触发的控制器对事件作出反应："
        "每一条“pod 已死”的消息都会启动一个替代者。但有些消息会被丢掉。第二次崩溃时丢了一条，控制器就永远停在4个副本，因为没有任何东西让它再去看一眼。"
        "<bookmark mark='b'/>电平触发的控制器每一轮都比较目标和现实。它起步较慢，每步一个 pod，但每次崩溃之后，无论丢了什么，它都只短缺一步。"
        "<bookmark mark='c'/>Kubernetes 的控制器就是这样工作的：一个事件只是一个提示，让它早点去看。",
    "All of this rests on one durable record of what is wanted.":
        "这一切都建立在一份关于“想要什么”的持久记录之上。<bookmark mark='a'/>你把目标写给 API 服务器，它是唯一与存储打交道的组件。它把每个对象都保存在 etcd 里，"
        "这是一个用第38部分的 Raft 复制的键值存储，所以每次写入都由多数派提交：三个成员能挺过一次故障，五个能挺过两次。<bookmark mark='b'/>控制器和节点代理彼此从不交谈；"
        "每一个都盯着 API 服务器上它关心的那些对象。<bookmark mark='c'/>每个对象都带着一个版本号，所以基于过时读取的更新会被拒绝，就像一次比较并交换。"
        "<bookmark mark='d'/>就连调度器也是一个控制器：它盯着那些还没有机器的 pod，把每一个绑定到一个节点上。它怎样选择，是下一章的内容。",
    # ------------------------------------------------------------------ s06_packing
    "Chapter five. Scheduling as bin packing.":
        "第五章：调度即装箱。",
    "Once a pod has no machine, the scheduler must choose one.":
        "一个 pod 一旦还没有机器，调度器就必须给它选一台。<bookmark mark='a'/>这就是装箱问题：物品的大小在0到1之间，箱子的大小是1，要用尽可能少的箱子。"
        "<bookmark mark='b'/>最简单而又合理的规则是首次适应：每个物品放进第一台还有空间的机器。<bookmark mark='c'/>在这里，它恰好装满了三台机器，第四台可以关掉。"
        "<bookmark mark='d'/>真实的调度器先筛掉那些容纳不了这个容器的机器，再给其余的机器打分：一条规则把工作分散开，另一条规则把机器装满。",
    "Recall partition, from Part 26: can some numbers be split":
        "回忆第26部分的划分问题：能不能把一些数分成和相等的两半？<bookmark mark='a'/>把每个数除以总和的一半，再问这些物品能否装进两个箱子。3、1、1、2、2、1，总和是10；3、1、1凑成5，2、"
        "2、1也是。<bookmark mark='b'/>3、3、3、1的总和也是10，但没有哪几个能凑成5：需要第三个箱子。<bookmark mark='c'/>所以一个快速的装箱程序就能解决划分问题，"
        "于是装箱是 NP 难的。区分两个箱子和三个箱子就已经很难了，所以除非 P 等于 NP，否则没有快速算法能保证好于最优解的1.5倍。",
    "We packed random instances with four classic rules, and":
        "我们用四条经典规则装了一批随机实例，并把每条规则与精确的最优解作比较，最优解由分支定界求出。<bookmark mark='a'/>下次适应只保持一台机器开着，平均比所需多用约四分之一的机器，最坏时多出一半。"
        "<bookmark mark='b'/>首次适应和最佳适应会回头查看每一台机器，与最优解相差约8%以内。<bookmark mark='c'/>降序首次适应先把工作从大到小排序，与最优解相差1%以内。"
        "<bookmark mark='d'/>排序胜出，因为先放下的大物品留下的空隙，可以由小物品来填。",
    "A proof says how badly a rule can do. <bookmark mark='a'/>":
        "一个证明能说出一条规则最坏会有多糟。<bookmark mark='a'/>给下次适应一串大小为一半的物品，与极小的物品交替出现。每个一半都会关闭它前面那台机器，所以16个物品要占8台机器；"
        "最优解把一半两两配对，再把极小的物品聚在一起，只用5台。<bookmark mark='b'/>随着这一族实例变大，比值向2攀升。<bookmark mark='c'/>它永远不会超过2："
        "任何两台相邻的机器装的总量都超过一台机器的容量，否则第二台的第一个物品就能放进第一台了。<bookmark mark='d'/>对于降序首次适应，David Johnson 在1973年证明了一个界："
        "最优解的九分之十一再加4；2007年，György Dósa 找到了紧的常数，九分之六。",
    "Real containers ask for more than one thing. <bookmark":
        "真实的容器需要的不止一样东西。<bookmark mark='a'/>我们的200个容器，每个都需要一些处理器和一些内存，只要其中一样用完，机器就满了：这就是向量装箱。总需求表明至少要39台机器。"
        "<bookmark mark='b'/>首次适应按每个作业较大的那项需求排序，用了43台，两种资源都大约九成繁忙。<bookmark mark='c'/>只按处理器排序，它用了63台，大约60%繁忙："
        "吃内存的作业排在最后，那时机器还有内存，却没有多余的处理器了。要装得好，就得把两类混在一起。",
    "The other half of scheduling is deciding who gives way.":
        "调度的另一半，是决定谁让路。<bookmark mark='a'/>Borg 给每个作业一个优先级：为用户服务的生产工作，以及可以等待的批处理工作。<bookmark mark='b'/>这里，"
        "一台装满批处理任务的机器遇上了一个生产任务。<bookmark mark='c'/>调度器抢占优先级最低的任务，它回到队列里，等着被放到别处；Kubernetes 的优先级类也是这样做的。"
        "<bookmark mark='d'/>批处理工作还会填满生产工作预留了、却没有用上的容量。<bookmark mark='e'/>回报是：根据 Borg 论文，如果把这两类工作放在不同的机器上，"
        "需要多出20%到30%的机器。",
    # ------------------------------------------------------------------ s07_autoscale
    "Chapter six. Autoscaling as control.":
        "第六章：自动伸缩即控制。",
    "An autoscaler watches how busy the servers are, and adds or":
        "自动伸缩器观察服务器有多忙，然后增加或减少一些服务器：这是一个反馈回路。<bookmark mark='a'/>负载到来；服务器分担它，这决定了它们的利用率；控制器测量利用率，然后启动或停止服务器。但测量是滞后的，新服务"
        "器启动也需要时间，所以控制器是在根据过去行动。<bookmark mark='b'/>Kubernetes 的水平 Pod 自动伸缩器，把副本数乘以测得的利用率与目标利用率之比，再向上取整。"
        "<bookmark mark='c'/>我们的控制器每次只走完差距的一个比例 K，依据的是 d 步之前的测量。K 等于1，就是 Kubernetes 的规则。",
    "We gave it a load that jumps from forty to a hundred":
        "我们给它一个负载，从每秒40个请求跳到100个。在60%的利用率下，合适的规模大约是17台服务器。<bookmark mark='a'/>延迟1步、增益0.3时，它超调到18台，然后稳定下来。"
        "<bookmark mark='b'/>延迟3步时，增益0.2仍然能稳定下来，但先超调到25台。<bookmark mark='c'/>增益为0.5时，它永远稳定不下来，在大约5台和100台之间来回摆动。"
        "<bookmark mark='d'/>增益为1，也就是 Kubernetes 的规则时，它在1台服务器和200台的配额之间猛烈来回撞击。变的只有增益。",
    "Here is why. <bookmark mark='a'/> Near the right size, each":
        "原因在这里。<bookmark mark='a'/>在合适规模附近，每一步修正的误差，是 K 乘以 d 步之前的误差。所以即使机群已经足够大，控制器还在继续增加，因为它依据的是旧的测量。"
        "<bookmark mark='b'/>只有当 K 保持在 dπ 除以 2d 加 1 的余弦的2倍以下时，误差才会逐渐消失：没有延迟时要小于2，延迟1步时要小于1，延迟3步时要小于约0.45。"
        "<bookmark mark='c'/>我们的四次运行，恰好落在曲线预测的位置。正如麦克斯韦（Maxwell）在1868年研究蒸汽机调速器时发现的那样：回路滞后得越多，它就必须越温和。",
    "Queueing theory supplies the target. <bookmark mark='a'/>":
        "排队论给出了目标。<bookmark mark='a'/>把服务器池建模为第31部分的队列，只是现在有 c 台服务器。请求以速率 λ 到达；有 k 台服务器在忙时，请求以 k 乘以 μ 的速率完成。"
        "<bookmark mark='b'/>在每一级之间平衡流量，得到：直到 c 为止，是 a 的 k 次方除以 k 的阶乘，之后是一条公比为 ρ 的几何尾部，ρ 就是每台服务器的负载。"
        "<bookmark mark='c'/>把尾部求和，就得到 Agner Erlang 在1917年给出的等待概率公式，平均等待时间也随之得出。<bookmark mark='d'/>两台服务器、1爱尔朗的负载：一个请求有"
        "三分之一的时候需要等待。",
    "Now size pools of very different scales with one promise: a":
        "现在，用同一个承诺来确定规模差别极大的各个服务器池：平均等待很短，并且最多五分之一的请求需要等待。<bookmark mark='a'/>10爱尔朗的负载需要14台服务器，忙碌程度只有71%。1000爱尔朗的负载需要10"
        "34台，忙碌程度达到97%。<bookmark mark='b'/>富余的容量随负载的平方根增长：这就是 Halfin 和 Whitt 在1981年提出的平方根配置法则。<bookmark mark='c'/>所以按比例"
        "来说，一个大的共享池所需的空闲服务器，远远少于许多小池子。这就是云本身背后的规模经济。",
    "Even a well-tuned reactive loop is late. <bookmark":
        "即使是调得很好的被动响应式回路，也是滞后的。<bookmark mark='a'/>它要过一个测量窗口才看到负载，它的服务器还要再过一个启动时间才到位，所以每个负载上升的早晨，它都不够用。"
        "<bookmark mark='b'/>但大多数负载是会重复的，按天重复，也按周重复。各大云如今提供的预测式伸缩，根据过去几周的数据预测接下来几个小时，并提前一个启动时间开启机器。<bookmark mark='c'/>"
        "被动响应式回路保留下来，作为应对意外的后备。下一章会缩短启动本身，第50部分会再回到为峰值做规划的问题。",
    # ------------------------------------------------------------------ s08_serverless
    "Chapter seven. Serverless.":
        "第七章：无服务器。",
    "In 2014 Amazon launched Lambda, and with it a new contract.":
        "2014年，亚马逊推出了 Lambda，随之而来的是一种新的契约。<bookmark mark='a'/>你根本不租机器。你上传一个函数，并指明哪些事件应该运行它：一个 Web 请求、一个到达存储的文件、队列上的一条消息"
        "、一个定时器。<bookmark mark='b'/>对每个事件，平台找到或启动一个实例，运行这个函数，并按它运行的毫秒数计费。<bookmark mark='c'/>没有事件，就没有实例，也没有账单：它可以缩容到零。"
        "<bookmark mark='d'/>这种自由的代价是无状态。实例随时可能消失，所以任何必须持久保存的东西都要放进存储或数据库，函数之间也通过它们来通信。伯克利的 Jonas 和同事们在2019年预言，这种风格将会主导"
        "云计算，并列举了这些限制。",
    "What does the per-millisecond bill buy? <bookmark mark='a'/>":
        "按毫秒计费能买到什么？<bookmark mark='a'/>服务器在存在的每一秒都要计费，无论忙还是闲。函数只在运行时计费。<bookmark mark='b'/>按亚马逊2024年的标价，一次运行100毫秒、配置0."
        "5 GB 内存的调用，每百万次的计算费用是83美分，另加每百万次20美分的请求费。<bookmark mark='c'/>现在让一台小服务器完全忙碌起来，每秒200个请求。它每小时的价格分摊到72万个请求上：每百万次大约"
        "13美分。<bookmark mark='d'/>所以按每个请求算，函数的成本差不多是忙碌服务器的8倍。只要服务器有超过大约87%的时间处于空闲，也就是每秒低于大约26个请求，函数就更划算，第十二章会画出这个盈亏平衡点。"
        "无服务器是在押注低利用率。",
    "The catch is the first request. <bookmark mark='a'/> When an":
        "难点在第一个请求。<bookmark mark='a'/>当一个事件到达而没有热实例时，平台必须启动一个：像第二章那样启动一台微虚拟机，启动语言运行时，再运行函数自己的初始化代码，加载它的库。这就是冷启动，它可能比请求本"
        "身耗时长得多。<bookmark mark='b'/>所以平台会在每个请求之后让实例再存活一段时间。保活时间短的时候，这12个请求中有6个是冷启动。<bookmark mark='c'/>保活时间长一些，只有2个是冷启动"
        "，但内存几乎整个小时都被预留着闲置，总得有人为它付钱。<bookmark mark='d'/>Shahrad 和同事们在2020年研究 Azure Functions 时发现，不同应用的调用频率相差许多个数量级，所以没有"
        "哪一个超时时间适合所有应用；他们的策略会学习每个应用典型的空闲时间。用户也会反击：花钱让实例保持热状态，或者从快照中恢复实例。",
    "How many instances does a function need? <bookmark":
        "一个函数需要多少个实例？<bookmark mark='a'/>第31部分中 John Little 的法则，也就是利特尔法则，给出了答案：在途的请求数，等于到达率乘以每个请求停留的时间。"
        "<bookmark mark='b'/>在大约每秒26个请求的盈亏平衡速率下，每个请求持续0.1秒，平均就是2到3个实例，突发时会更多。<bookmark mark='c'/>每秒1000个请求时，就是100个。"
        "<bookmark mark='d'/>平台对此设了上限。亚马逊的默认值是每个账户在每个区域最多1000个并发执行，所以一个100毫秒的函数最多大约每秒1万个请求，超过上限的请求会被限流，也就是被拒绝，由调用方重试。一次"
        "调用最多运行15分钟。<bookmark mark='e'/>而最先触及的限制，往往在函数的后面：1000个实例，每个都有自己的连接，可能压垮一个原本只预期几十个连接的数据库。",
    # ------------------------------------------------------------------ s09_storage
    "Chapter eight. Object storage and eleven nines.":
        "第八章：对象存储与十一个九。",
    "Clouds sell storage in three shapes. <bookmark mark='a'/>":
        "云以三种形态出售存储。<bookmark mark='a'/>块存储就是一块磁盘：编了号的块，原地读写，挂载在一台机器上；也就是第34部分的磁盘，只是隔着网络。<bookmark mark='b'/>文件存储加上了层次结"
        "构中的名字，允许程序打开一个文件，定位并改写中间的字节，还提供用于共享的加锁。<bookmark mark='c'/>对象存储放弃了其中的大部分。一个存储桶把键映射到完整的对象，你通过 HTTP 对它们执行 put、ge"
        "t 或 delete。没有任何东西能原地修改，键里的斜杠也只是普通字符。<bookmark mark='d'/>作为回报，它几乎可以无限扩展，而且很便宜：按亚马逊2024年的标价，每 GB 每月大约2.3美分。",
    "What does a read see? <bookmark mark='a'/> A writer's put":
        "一次读取会看到什么？<bookmark mark='a'/>写入者的 put 成功了，然后一个读取者请求这个对象。<bookmark mark='b'/>在最初的14年里，S3 在大多数情况下会立刻显示一个全新的键，但覆"
        "盖写或删除可能要过一阵子才能显现：这就是第39部分的最终一致性。<bookmark mark='c'/>2020年12月，亚马逊让每一次读取都变成强一致的：一旦 put 或 delete 成功，之后的每一次 get 和列"
        "举都会反映它。<bookmark mark='d'/>对一个键的每次更新都是原子的，两个竞争的写入者中较晚的那个获胜，而且没有跨键的事务。第46部分正是在这些保证之上构建出完整的表。",
    "How can an object outlive its disks? <bookmark mark='a'/>":
        "一个对象怎么能比它的磁盘活得更久？<bookmark mark='a'/>把它切成10个数据分片，再用第28部分的 Reed–Solomon 码计算出4个校验分片：14个中的任意10个都能重建它。"
        "<bookmark mark='b'/>然后把分片分散到不同的故障域，这里是7个机架、每个机架2个，这样没有哪块磁盘、哪个机架或哪路供电持有太多分片。<bookmark mark='c'/>一块磁盘坏了；系统用10个幸存"
        "的分片，在别处重建它的那个分片。<bookmark mark='d'/>即使丢了整个机架，再加上另外两块磁盘，也还剩10个，对象依然存活。<bookmark mark='e'/>三个完整副本只能容忍两次损失，并且要存储三"
        "倍的数据；这种编码能容忍四次，只用1.4倍。",
    "How long until data is lost? <bookmark mark='a'/> Model it":
        "要过多久数据才会丢失？<bookmark mark='a'/>把它建模为一条马尔可夫链，状态记录失效分片的数目。每个存活的分片以速率 λ 独立地失效，这里是每年2%；失效的分片以速率 μ 修复，大约需要一天。"
        "<bookmark mark='b'/>对于三副本，这条链先以3λ、再以2λ、再以 λ 的速率向右移动，最后一个状态就是数据丢失。<bookmark mark='c'/>从每一个受损的状态，修复都会把它拉回来。"
        "<bookmark mark='d'/>攀登每一级所需的期望时间，考虑到那些把我们送回去的修复，满足这个递推式，而数据丢失前的平均时间就是各级之和。<bookmark mark='e'/>对于三副本：大约27亿年。"
        "<bookmark mark='f'/>用夸大了的速率对同一条链做模拟，结果相差不到2%。",
    "Now compare schemes. <bookmark mark='a'/> One copy is lost":
        "现在来比较各种方案。<bookmark mark='a'/>一个副本每年有2%的概率丢失：不到两个九。一个方案每多吸收一次故障，平均时间就乘以几千，因为修复只要一天，而磁盘能用几十年：两副本大约5.7个九，三副本大约9."
        "4个九。<bookmark mark='b'/>纠删码用更少的代价做得更好：6个数据分片加3个校验分片，达到十一个九，只用1.5倍的数据。<bookmark mark='c'/>亚马逊把 S3 设计为十一个九：存储100"
        "0万个对象，预计大约每1万年丢失一个。<bookmark mark='d'/>但这一切都假设故障是独立的。第十三章会展示，当它们不独立时会发生什么。",
    # ------------------------------------------------------------------ s10_network
    "Chapter nine. Cloud networking.":
        "第九章：云网络。",
    "Every tenant in the warehouse wants what looks like its own":
        "仓库里的每个租户，都想要一张看起来属于自己的私有网络。<bookmark mark='a'/>虚拟私有云给了它一张：一个由它自己选择的地址段，这里用第36部分的记法是 10.0.0.0/16，再切分成子网，每个可用区一个"
        "。<bookmark mark='b'/>路由表决定数据包去哪里：地址段内的一切都留在本地，其余一切都送往通向互联网的网关。<bookmark mark='c'/>安全组是挂在每台机器虚拟网卡上的防火墙。它们是有状态的，"
        "所以一个被允许的连接，它的回复也会被放行。<bookmark mark='d'/>这些线缆没有一根真实存在。两个租户可以都选择 10.0.1.5，在同一张物理网络上，却永远看不到对方的数据包。这是怎么做到的？",
    "The answer is encapsulation, Part 36's idea of a packet":
        "答案是封装，也就是第36部分中把一个数据包装在另一个数据包里传送的思想。<bookmark mark='a'/>一台虚拟机发出一个普通的数据包，从 10.0.1.5 发往 10.0.2.7。这些地址对物理网络毫无意义。"
        "<bookmark mark='b'/>主机上的虚拟交换机查找这个目的地在哪里：对这个租户来说，它是另一台物理主机上的一台虚拟机。<bookmark mark='c'/>于是它把这个数据包包进一个新的数据包，发往那台主机"
        "，并带上一个标明该租户网络的小报头。在2014年的 VXLAN 标准里，这个报头是8字节，其中有一个24位的网络号，可以容纳大约1600万张网络。<bookmark mark='d'/>接收端主机把它拆开，交给正确租户的"
        "机器。每个数据包都多带大约50字节，这就是为什么这类网络通常只允许稍小一点的数据包。<bookmark mark='e'/>这个映射就是控制平面，由第四章那样的控制器来保持它的正确。亚马逊在自己的网卡上运行数据路径，谷歌"
        "则在每台主机上用软件运行。",
    "A service needs one address in front of many machines.":
        "一个服务需要在许多机器前面放一个地址。<bookmark mark='a'/>托管的负载均衡器就是这个地址。它把连接分散到健康的后端上，检查每个后端的健康状况，并停止向任何失效的后端发送新的工作。它可以在第四层按连接来均"
        "衡，也可以在第七层读取每个 HTTP 请求。<bookmark mark='b'/>谷歌在2016年描述的 Maglev，用软件在普通机器上做这件事，它对每个连接做哈希，使得即使负载均衡器来来去去，这个连接的数据包也一直"
        "到达同一个后端。<bookmark mark='c'/>为了走向全球，云使用任播。同一个地址通过 BGP 同时从许多站点通告出去，互联网的路由器按照它们的路由，把每个客户端带到最近的那个站点。DNS 根服务器和内容分发网"
        "络就是这样工作的，其余部分由第48部分来构建。",
    "Finally, the line on the bill that surprises people.":
        "最后，是账单上让人吃惊的那一行。<bookmark mark='a'/>把数据搬进云是免费的。把它搬出去到互联网上，按亚马逊2024年的标价，每 GB 要9美分，在批量折扣之前大约每 TB 90美元。可用区之间的流量也要"
        "计费。<bookmark mark='b'/>对比一下存储它的价格：每 GB 每月2.3美分。把一个对象发送出去一次的花费，相当于把它保存将近4个月。<bookmark mark='c'/>我们那30本小说，25 MB，"
        "下载一次大约花费五分之一美分：对一个读者无害，对几百万个读者就不是了。<bookmark mark='d'/>所以数据有引力。计算移动到数据所在的地方，靠近用户的缓存吸收重复的下载，正如第48部分将会展示的；而离开的代价"
        "，也是客户留下来的一个原因。",
    # ------------------------------------------------------------------ s11_iac
    "Chapter ten. Infrastructure as code.":
        "第十章：基础设施即代码。",
    "Cloud resources can be made by hand, by clicking through a":
        "云资源可以手工创建，在网页控制台里一路点下去。<bookmark mark='a'/>先建一个网络，再在里面建一个子网，然后是一个数据库。这样做一次是行得通的。但事后没人说得清是谁点了什么，"
        "也没人能在另一个区域把同样的东西再建一遍。<bookmark mark='b'/>基础设施即代码则把期望的状态写下来：每一个网络、数据库和服务，连同它的设置和它用到的其他资源，都写在一个文件里。"
        "<bookmark mark='c'/>这个文件放在版本控制里，所以对生产环境的一次修改就是一次提交：它要经过计划、评审和应用，和任何其他代码修改一样。<bookmark mark='d'/>1993年，"
        "Mark Burgess 的 CFEngine 为机器的配置做到了这一点；2011年的 CloudFormation 和2014年的 Terraform，则为整片云做到了这一点。",
    "How does a tool turn that file into a cloud? It compares two":
        "工具是怎样把那个文件变成一片云的？它比较两份描述。<bookmark mark='a'/>一边是现有的东西：Terraform 维护一个状态文件，记录它创建过的一切，并通过云自己的接口刷新它。另一边是代码声明的东西。"
        "<bookmark mark='b'/>按名字把它们一一配对。网络和子网两边一致，所以它们什么都不会发生。数据库存在，但太小了，所以要更新它。队列和服务已经声明了，却不存在，所以要创建它们。而旧的缓存存在，却不再被声明，"
        "所以要销毁它。<bookmark mark='c'/>这份差异就是计划：新增两个，修改一个，销毁一个。在动任何东西之前，它会被打印出来并经过评审；而在数据库旁边写着“销毁”的那一行，正是评审者要找的东西。",
    "The plan says what to do, but not in what order. <bookmark":
        "计划说明了要做什么，却没说按什么次序做。<bookmark mark='a'/>次序由代码里的引用给出：服务用到子网、数据库和队列；数据库位于子网中；子网位于网络中。它们构成一个有向无环图。"
        "<bookmark mark='b'/>工具按拓扑顺序应用这些修改，用的就是第18部分的算法，这样任何东西都不会在它所需要的东西之前被创建。先是数据库扩容；然后队列出现；最后才是同时用到这两者的服务。销毁则反过来，"
        "每个资源都在它所用的东西之前销毁；我们的规划器把销毁放在所有其他操作之后执行，所以旧缓存最后才去掉。<bookmark mark='c'/>而且，因为数据库和队列彼此不依赖，它们可以同时修改。这又是第41部分的构建系统，"
        "只是原来是文件的地方，换成了机器和网络。",
    "Code and cloud agree only until someone changes the cloud":
        "代码和云保持一致，只到有人直接修改云为止。<bookmark mark='a'/>应用之后，三者是一致的：代码、状态文件，还有真实的数据库。<bookmark mark='b'/>然后，在一次事故中，"
        "有人在控制台里手工把数据库调大了。云已经偏离了代码，发生了漂移，而没有任何东西报告这一点。<bookmark mark='c'/>下一次计划从云中刷新它的状态，发现了差异，并提议把它撤销：一项没人写过的修改。"
        "<bookmark mark='d'/>必须有人做决定：要么应用，把它改回去；要么修改代码，把它保留下来。<bookmark mark='e'/>团队会定时运行计划，一有差异就报警。"
        "第四章的 Kubernetes 控制器，就是同一个想法不停地运行：它对着当前的状态一遍又一遍地调和，漂移只会持续几秒钟。",
    "Drift has a deeper cure: never change a running machine at":
        "漂移还有一个更根本的治法：永远不去修改一台正在运行的机器。<bookmark mark='a'/>一台就地打补丁的服务器会积攒历史。一台打了第七号补丁，还被人手工改过；它的孪生兄弟打了第八号补丁和一个热修复。"
        "两台都叫 Web 服务器，却没有两台是一样的：它们是雪花服务器，谁也没法再建出一台来。<bookmark mark='b'/>不可变基础设施把一切都烘焙进一个镜像，每台机器都从它原样启动。"
        "<bookmark mark='c'/>要改任何东西，就构建一个新镜像，用它启动新机器，再把旧机器一台一台地退役。要回滚，就重新指向旧镜像。<bookmark mark='d'/>因为镜像是内容寻址的，"
        "就像第三章和第41部分那样，一个名字恰好对应一组字节，从它启动的每一台机器都是一样的。",
    # ------------------------------------------------------------------ s12_tenancy
    "Chapter eleven. Neighbours, regions and failure domains.":
        "第十一章：邻居、区域与故障域。",
    "A virtual machine gets its own cores and memory, but not":
        "一台虚拟机有自己的核心和内存，但芯片上并不是所有东西都被分开了。<bookmark mark='a'/>这里，两个租户共用一个处理器。每个租户有两个核心，带私有缓存；末级缓存和内存总线是共享的，"
        "而租户 A 的工作集放得下。<bookmark mark='b'/>接着，租户 B 流式地读过好几 GB 的数据。它的缓存行把 A 的缓存行挤出了共享缓存，第9部分的未命中又回来了，A 变慢了，尽管 A 什么都没改："
        "这就是吵闹的邻居。<bookmark mark='c'/>更新的处理器也能把这些分开。Intel 的缓存分配技术给每个租户分配缓存中属于它自己的那几路，而内存带宽分配则限制它在总线上的份额。",
    "How does a cluster notice? <bookmark mark='a'/> Google's":
        "集群怎么察觉到这一点？<bookmark mark='a'/>Google 的 CPI 平方，由 Xiao Zhang 和同事在2013年描述，它监视每个任务的每条指令周期数，当任务的数据不断在缓存中未命中时，"
        "这个值就会上升；它还学习每个作业在每种机器上的通常值。<bookmark mark='b'/>当一个任务远远高出这个值时，系统就去找那个在同一时刻 CPU 使用率上升的邻居，<bookmark mark='c'/>"
        "给它设上限，受害者就恢复了。<bookmark mark='d'/>这种差异是可以测量的：Jörg Schad 和同事在2010年发现，同一种 EC2 实例类型运行同一个基准测试，速度却各不相同；而在扇出中，"
        "正如第39部分所示，差异就变成了长尾。",
    "A shared cache also leaks. <bookmark mark='a'/> In prime and":
        "共享的缓存还会泄露信息。<bookmark mark='a'/>在“填充与探测”（prime and probe）中，攻击者用自己的缓存行把缓存的每一组都填满。<bookmark mark='b'/>然后受害者运行。"
        "一次查表，查的地址取决于一个秘密，它把攻击者的一个缓存行逐出了。<bookmark mark='c'/>攻击者再读一遍自己的缓存行，并且计时：有一组很慢，于是它就知道受害者查的是哪里。"
        "<bookmark mark='d'/>2006年，Dag Arne Osvik、Adi Shamir 和 Eran Tromer 用这种方法恢复出了 AES 密钥；2009年，"
        "Thomas Ristenpart 和同事展示了如何在 Amazon 的云中，把一台虚拟机放到选定的目标旁边。防御的办法是：不让租户共用核心，对缓存进行分区，以及使用内存访问不依赖于秘密的代码。",
    "Clouds are built around failures that come together.":
        "云是围绕会一起发生的故障构建起来的。<bookmark mark='a'/>一个区域是一个都市圈，里面有几个可用区。Amazon 把它的可用区描述为各自独立的建筑，有自己的电力和网络，彼此相距许多公里，"
        "但都在100公里之内：远到不会一起出故障，近到可以同步复制。<bookmark mark='b'/>每一层都是一个故障域，也就是一组会一起出故障的东西。<bookmark mark='c'/>一台主机会坏掉一块磁盘，"
        "或者内核崩溃。<bookmark mark='d'/>一个机架共用一路供电和一台交换机。<bookmark mark='e'/>一个可用区可能断电，或者失去冷却。<bookmark mark='f'/>"
        "而在2017年2月，一条输错的命令让北弗吉尼亚的 Amazon S3 宕机了大约4个小时。",
    "Placement turns failure domains into availability. <bookmark":
        "放置把故障域变成了可用性。<bookmark mark='a'/>第八章的编码把一个对象切成14个分片，其中任意10个就能重建它。在7个机架里各放两个。<bookmark mark='b'/>一个机架坏了：还剩12个。"
        "第二个：剩10个，仍然够用。只有同时坏掉第三个机架，才会丢失这个对象；而如果14个分片都在同一个机架里，第一次故障就会丢失它。<bookmark mark='c'/>同样的规则也保护着第38部分的 Raft。"
        "5个副本按两个、两个、一个分布在3个可用区里，失去任何一个可用区都能挺过去：5个里剩3个，仍然是多数派。<bookmark mark='d'/>如果按三个和两个分布在两个可用区里，失去较大的那个就只剩两个：没有多数派。"
        "<bookmark mark='e'/>调度器把这叫作分散约束；它和第五章的装箱是相互拉扯的。",
    "Regions are also legal boundaries. <bookmark mark='a'/>":
        "区域也是法律上的边界。<bookmark mark='a'/>根据欧盟自2018年起施行的《通用数据保护条例》，个人数据只有去往被认定为保护充分的国家，或者在特定的保障措施之下，才能离开欧洲经济区。"
        "<bookmark mark='b'/>欧洲的数据可以在欧洲的各个区域之间自由流动；而放在美国的一份副本就需要法律依据；2020年，欧盟法院在被称为 Schrems II 的案件中，推翻了“隐私盾”框架。"
        "<bookmark mark='c'/>光在光纤中每毫秒大约传播200公里，所以一次要跨越大洋才能确认的写入，要等几十毫秒。区域之间的复制通常是异步的，一次区域级的故障转移，可能会丢掉最后几秒的写入。",
    # ------------------------------------------------------------------ s13_bill
    "Chapter twelve. Cost, carbon, and the Job's bill.":
        "第十二章：成本、碳排放，以及那项任务的账单。",
    'f"When is paying per request cheaper than renting a':
        "什么时候按请求付费，比租一台机器更便宜？<bookmark mark='a'/>拿一个运行{s['ms']}毫秒、带半 GB 内存的函数来说。按 Amazon 的标价，"
        "100万次调用大约花费{1000000.0 * s['per_request']:.2f}美元，所以它每个月的账单与流量成正比地增长。<bookmark mark='b'/>一台服务器无论忙闲，每个月的费用都一样，"
        "这里是一台小型实例，每秒能处理200个请求。<bookmark mark='c'/>两条线在每秒大约{be:.0f}个请求的稳定流量处相交。低于这个值，以及任何突发的或很少出现的流量，函数更划算；高于它，"
        "一台保持繁忙的机器更便宜，往往便宜得多。答案取决于利用率，这又是第五章的装箱问题。",
    'f"Providers sell their spare capacity cheaply, as':
        "云服务商把闲置的容量便宜地卖出去，叫作竞价实例，条件是它们可以在很短的通知之后把容量收回。<bookmark mark='a'/>我们模拟了一个在竞价机器上运行的10小时批处理作业，价格按典型的折扣计算，"
        "平均每10小时被中断一次。<bookmark mark='b'/>没有检查点时，每次中断都会让作业回到起点：它平均要花{sp['rows'][0]['hours']:.0f}小时，而且无论如何都要花掉按需价格的一半以上。"
        "<bookmark mark='c'/>每隔半小时左右做一次检查点，它不到11小时就能完成，费用只比按需价格的三分之一多一点。<bookmark mark='d'/>最佳的间隔，"
        "要在做检查点的代价和中断时丢失的工作之间取得平衡；John Young 1974年的规则，即两倍的检查点代价除以故障率，再开平方，给出{60 * sp['young_interval']:.0f}分钟，"
        "接近模拟找到的结果。",
    "The ledger gets row sixteen. <bookmark mark='a'/> The Job":
        "账本添上了第16行。<bookmark mark='a'/>那项任务拆分到云中的16个函数上：如果文本已经在存储里等着，函数也已经预热，墙钟时间不到十分之一秒，账单大约是千分之三美分。"
        "<bookmark mark='b'/>账本第一次需要第二列。现在评判一个设计，除了看它跑得多快，还要看它运行起来花多少钱。",
    "Behind every bill is energy. <bookmark mark='a'/> The":
        "每一份账单的背后都是能源。<bookmark mark='a'/>国际能源署估计，2022年数据中心大约用掉了全世界电力的1%到1.5%，而 AI 的增长正在把这个比例推高。<bookmark mark='b'/>"
        "效率从建筑本身开始：电能使用效率是总功率除以到达计算机的功率，最好的机群报告的数值大约是1.1。<bookmark mark='c'/>电网的碳强度在一天之中不断变化，所以灵活的工作，比如每晚的批处理作业，"
        "可以挪到电网最清洁的时段或区域去做。<bookmark mark='d'/>而最便宜的能源，是你从来没有运行的计算：账本上每一行让那项任务变快的改进，也都让它变小了。",
    # ------------------------------------------------------------------ s14_frontier
    "Chapter thirteen, the frontier. How close to optimal can a":
        "第十三章，前沿：一片云能运行得离最优多近？",
    'f"Chapter eight derived durability from independent':
        "第八章在故障相互独立的前提下推导出了持久性。前沿就是这个假设所掩盖的东西。<bookmark mark='a'/>一个10加4的 Reed–Solomon 码，在分片各自独立出故障的情况下，"
        "每年大约能达到{rs['nines']:.0f}个九。<bookmark mark='b'/>现在改成整个机架出故障，每个机架大约20年坏一次，修复要一天。在7个机架里各放两个分片，只有当3个机架同时宕机时，"
        "数据才会丢失，持久性降到大约{-math.log10(c['p_loss_year_spread']):.0f}个九。<bookmark mark='c'/>把所有分片都放进一个机架，一次机架故障就会丢失数据："
        "只比一个九多一点点。<bookmark mark='d'/>真实的持久性是由相关故障决定的：一路供电，一次推送到所有地方的固件更新，一个同时存在于每个副本里的 bug。测量这些故障并为它们建模，仍然是一个开放问题。",
    "f\"Chapter five's heuristics show how much knowing":
        "第五章的启发式算法，显示了预知未来值多少。<bookmark mark='a'/>降序首次适应在装箱之前先把所有物品排好序，在我们的实例上，"
        "它与最优解的差距在{100 * (p['first fit decreasing'] - 1):.0f}%以内；下次适应从不回头看，差距是{100 * (p['next fit'] - 1):.0f}%。"
        "但真实的调度器是在线的：请求一个接一个地到达，也没人告诉你一台虚拟机会存活多久。<bookmark mark='b'/>一条新的理论路线，即学习增强算法，"
        "始于2018年的 Thodoris Lykouris 和 Sergei Vassilvitskii，它给算法提供一个模型的预测，并证明两件事：预测正确时，它接近最优；预测错误时，它也绝不会比经典的保证差很多。"
        "<bookmark mark='c'/>实践中，调度器现在会预测每台虚拟机会运行多久，这样就能把会一起结束的工作装进同一批机器，再把这些机器腾空、修理或者关掉。",
    "Isolation is the cloud's other frontier. <bookmark":
        "隔离是云的另一个前沿。<bookmark mark='a'/>机密计算让处理器用虚拟机监控程序永远看不到的密钥，来加密虚拟机的内存，这样租户就不必信任云服务商自己的软件，还能通过远程证明，检查自己运行在什么东西上面。"
        "<bookmark mark='b'/>与之对立的是侧信道：共用一个核心、一块缓存或者内存带宽的租户，能够互相测量，正如第8和第9部分所示，而每一种防御都要付出速度的代价。<bookmark mark='c'/>"
        "而且硬件正在被拆开：内存和加速器在整个机架的范围内池化，这样浪费更少，却带来了新的延迟和新的故障方式。<bookmark mark='d'/>同时做到可证明、低成本而又完整的隔离，仍然是一个开放问题。"
        "经过验证的内核已经有了，第54部分会讲到；快速的虚拟机监控程序也有了；但在云的规模上，还没有二者兼得的。",
    "Open problems. <bookmark mark='a'/> Durability models":
        "开放问题。<bookmark mark='a'/>用真实的相关故障校准过的持久性模型，以及能被证明可以限制这些故障的数据放置方案。<bookmark mark='b'/>在作业也会离开的情况下，多个维度上的在线装箱，"
        "无论有没有预测。<bookmark mark='c'/>为有延迟、有噪声、彼此耦合的服务设计的自动伸缩控制器，并且带有稳定性的保证。<bookmark mark='d'/>以及碳最优的调度：在时间和空间上安排工作，"
        "在满足截止期限的同时，让排放最小。<bookmark mark='e'/>这一部分的研究题，要求一个在线算法，利用预测，把寿命未知的作业装进具有多种资源的机器里，预测准确时接近最优，预测不准时依然稳健。",
    # ------------------------------------------------------------------ s15_outro
    "What we built in this part. Control loops that compare what":
        "这一部分我们搭建了什么。控制回路：比较应有的状态和现有的状态，弥合两者的差距，并且在事件丢失时依然正确。调度即装箱，它是 NP 困难的，而那些能先把工作排好序的启发式算法，离最优只差几个百分点。自动伸缩器即反馈控制器，"
        "它是趋于稳定还是来回振荡，取决于它的增益和它的延迟；还有爱尔朗（Erlang）公式，告诉你一个队列需要多少台服务器。从马尔可夫链推导出的持久性，以及在实践中决定持久性的相关故障。还有一份账单，涵盖一切。一个想法贯穿始终："
        "云就是这个系列的种种想法放大到建筑物的规模，而每一个决定都有价格。",
    "Where this comes back. Part 46 builds logs, streams and":
        "它们会在哪里再出现。第46部分在这套基础设施上构建日志、流和数据仓库。第47部分在成千上万台机器上运行一个搜索引擎。第48和第49部分用负载均衡器、缓存和队列设计完整的系统。第50部分让它们持续运行，"
        "靠的是服务等级目标和容量规划。而第60部分会打开如今塞满数据中心的加速器。",
    "In practice. Declare the state you want in code, let":
        "实践中。用代码声明你想要的状态，让控制器向它收敛，永远不要手工修补生产环境。根据测量结果确定容器的大小，并按每一种资源来装箱，而不只是处理器时间。伸缩时用适中的增益和较短的测量延迟，扩容要快，缩容要慢。"
        "把副本分散到各个可用区和机架上，并且要测试数据的恢复，而不只是备份。还有，给每个资源打上它的所有者标签，用带检查点的竞价容量运行批处理工作，并留意把数据移出去的成本。",
    "Six problems, with full solutions in the part's notes. Pause":
        "六道习题，完整解答在这一部分的笔记里。可以在任何一道上暂停。第五道是一道动手题：给我们的调和器加上第二种资源，它依赖于第一种，并证明在随机删除之后，它能按正确的次序收敛。最后一道，标着星号，是一道研究题："
        "为寿命未知的作业装箱，借助可能出错的预测。",
    "Next time, Part 46: logs, streams and warehouses. Every":
        "下一次，第46部分：日志、流与数据仓库。每家公司的数据最后都会进入一个只追加的日志和一个列式的数据仓库，中间是流处理器，持续地计算答案；而难点在于时间：事件会迟到，会乱序，还会不止一次地到达。"
        "那项任务变成了在一条小说流上实时更新的前20名。",
    "The books and papers this part follows are on screen and in":
        "这一部分所依据的书和论文，列在屏幕上，也在笔记里。感谢收看。",
}

PHRASES = {"one": "一", "two": "两", "three": "三", "four": "四", "five": "五", "six": "六", "seven": "七",
           "eight": "八", "nine": "九", "ten": "十"}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
