"""Chinese narration for cs50: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第50部分：保持运行"

CHAPTERS = {
    "Hook": "三份事后复盘",
    "Availability": "1. 可用性的算术",
    "Budgets": "2. 服务级目标与错误预算",
    "Failure": "3. 系统如何失败：灰色、级联、亚稳态",
    "Retries": "4. 超时、重试、退避与抖动",
    "Defences": "5. 断路器、舱壁与负载削减",
    "Redundancy": "6. 冗余",
    "Metrics": "7. 指标，以及平均值为什么会说谎",
    "Traces": "8. 日志与追踪",
    "Omission": "9. 协调遗漏",
    "Profiling": "10. 性能剖析与火焰图",
    "Method": "11. 性能方法与容量",
    "Incidents": "12. 事故与事后复盘",
    "Chaos": "13. 混沌工程",
    "Job": "14. 故障之下的那项任务服务",
    "Frontier": "15. 前沿：灰色故障与亚稳态",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "It's seven in the morning. Are you awake? calls a voice up the stairs. Yes! comes the answer, clear and cheerful.":
        "早上七点。有人朝楼上喊：醒了吗？醒了！回答又响亮又快活。<bookmark mark='a'/>说这话的人已经又睡着了。<bookmark mark='b'/>问题问了，答案也对，可没有人起床。<bookmark mark='c'/>当父母的都知道该怎么办。别问。听脚步声。",
    # ------------------------------------------------------------------ the opening
    "Before a new car goes on sale, its makers drive it into a wall. They do it again with a seat belt, and again with an airbag.":
        "新车上市之前，厂家会让它撞墙。系上安全带再撞一次，装上气囊又撞一次。<bookmark mark='a'/>同样的车，同样的墙，同样的速度。<bookmark mark='b'/>变的只有保护措施，所以他们知道每一样值多少。<bookmark mark='c'/>我们有一个小服务，还有三种运行它的办法。墙来了。",
    # ------------------------------------------------------------------ the opening
    "One Tuesday morning the fire bell rings, and the whole school walks out into the yard. There's no fire.":
        "一个星期二的早上，火警铃响了，全校走到操场上。并没有着火。<bookmark mark='a'/>但校长发现后门从春天起就一直锁着。<bookmark mark='b'/>大家都嫌麻烦，天还下着雨。<bookmark mark='c'/>可他们是在没人受伤的一天知道门的事的。你敢对一家公司的计算机也来这么一下吗？",
    # ------------------------------------------------------------------ the opening
    "A pan of oil catches fire on the stove. Nobody asks whose idea it was to make chips.":
        "灶上的一锅油着火了。没人会问炸薯条是谁的主意。<bookmark mark='a'/>你关掉火，盖上锅盖。<bookmark mark='b'/>过后才是提问的时候。锅盖为什么在另一个房间？警报器为什么没响？<bookmark mark='c'/>如果你一上来就冲着做饭的人吼，下一次就没人会告诉你了。",
    # ------------------------------------------------------------------ the opening
    "Somebody is crawling about under a street lamp at night, looking for their keys. Did you drop them here?":
        "夜里，有人趴在路灯下找钥匙。是掉在这里的吗？<bookmark mark='a'/>不是，掉在那边，黑的地方。可这里亮一些。<bookmark mark='b'/>这是个老笑话，可人们就是这样找计算机变慢的原因的。<bookmark mark='c'/>一张老老实实的检查清单，比光线好更管用。",
    # ------------------------------------------------------------------ the opening
    "Where does your day go? You could write down everything, and do nothing else.":
        "你的一天都去哪儿了？你可以把每件事都记下来，那就没空做别的了。<bookmark mark='a'/>或者，闹钟在不固定的时刻响，你只记下那一刻正在做的事。<bookmark mark='b'/>记了一百条，有四十条写着手机。所以一天里大约四成的时间花在了那里。<bookmark mark='c'/>你从来没掐过表。能不能也这样去问一个程序？",
    # ------------------------------------------------------------------ the opening
    "How long do people wait for the bus? Every time you catch it, you write down how long you stood there.":
        "大家等公交要多久？每次坐车，你都记下自己站了多久。<bookmark mark='a'/>有一天，两个小时都没来车。你记了下来：一百次短的里面，有一次长的。<bookmark mark='b'/>可在那两个小时里，还有六十个人来到站台，也都在等。<bookmark mark='c'/>你的本子说公交没问题。它漏掉了谁？",
    # ------------------------------------------------------------------ the opening
    "Sunday lunch is an hour late, and everyone wants to know why.":
        "周日的午饭晚了一个小时，大家都想知道为什么。<bookmark mark='a'/>沙拉用了十分钟，酱汁十五分钟，烤肉两个小时。<bookmark mark='b'/>有人保证下次切菜快一点。一点用也没有。沙拉早就好了，一直在等烤肉。<bookmark mark='c'/>很多事同时进行的时候，只有一部分会让你迟到。是哪些？",
    # ------------------------------------------------------------------ the opening
    "You can't swim, and you come to a river. A sign says: average depth, one metre.":
        "你不会游泳，来到一条河边。牌子上写着：平均水深一米。<bookmark mark='a'/>你敢蹚过去吗？<bookmark mark='b'/>岸边的水只到脚踝。河中央有三米深。牌子上写的一点没错。<bookmark mark='c'/>大多数网站都有这样一块牌子，而有些访客，正站在河中央。",
    # ------------------------------------------------------------------ the opening
    "There's been a spare wheel in the boot of the car for nine years.":
        "车的后备厢里有一个备胎，放了九年。<bookmark mark='a'/>一个下雨的夜晚，轮胎爆了，备胎拿出来一看，也是瘪的。<bookmark mark='b'/>或者备胎没问题，可有两个轮子压上了同一片碎玻璃。<bookmark mark='c'/>所以，备用的要几个，放在哪里，上次试用又是什么时候？",
    # ------------------------------------------------------------------ the opening
    "A small café has one cook, and fifty people come in for lunch. The waiter takes every order.":
        "一家小咖啡馆只有一位厨师，午饭时来了五十个人。服务员把每一单都接了。<bookmark mark='a'/>一小时后，客人放弃离开，厨师还在给空椅子煎鸡蛋。<bookmark mark='b'/>隔壁的服务员对最后三十位说：抱歉，满了。<bookmark mark='c'/>二十个人好好吃了顿午饭。会说不，才能做成事。",
    # ------------------------------------------------------------------ the opening
    "Two people meet in a narrow corridor. Both step to the left. Both say sorry, and step to the right.":
        "两个人在狭窄的走廊里迎面相遇。都往左让。都说对不起，又都往右让。<bookmark mark='a'/>再来一遍。<bookmark mark='b'/>客气没用，动作快也没用。他们太像了。<bookmark mark='c'/>直到其中一个碰巧多等了一会儿，事情才结束。现在，把一千台计算机放进那条走廊。",
    # ------------------------------------------------------------------ the opening
    "At eight o'clock two cars bump into each other on the motorway. By half past, both have been towed away.":
        "早上八点，高速公路上两辆车撞了一下。八点半，两辆车都被拖走了。<bookmark mark='a'/>十点钟，你还堵在几公里长的车龙里，一动不动。<bookmark mark='b'/>等你终于到了那个地方，除了一点碎玻璃，什么也没有。<bookmark mark='c'/>起因早就消失了。那么，是什么让大家一直堵着？",
    # ------------------------------------------------------------------ the opening
    "A school lets you be late three times a term. Then there's a letter home.":
        "学校允许你每学期迟到三次。再迟到就给家里寄信。<bookmark mark='a'/>有个学生为了保险，每天五点起床。<bookmark mark='b'/>另一个把三次机会留给了值得的早晨。<bookmark mark='c'/>还有一个，第一周就迟到了两次。还什么事都没发生，可该有人担心了。这到底算有多糟？",
    # ------------------------------------------------------------------ the opening
    "It takes four trains to reach your grandmother, each on time nine times in ten.":
        "去外婆家要换四趟火车，每一趟十次里有九次准点。<bookmark mark='a'/>可四趟都顺利的机会大约只有三分之二。<bookmark mark='b'/>你上了两个闹钟。每个十天里有一天不响，两个都不响，一百天才有一次。<bookmark mark='c'/>链条每多一环就更弱，成对的却更强。那么，一个由五十个部件组成的网站呢？",
    # ------------------------------------------------------------------ the opening
    "In 2015 Marc Brooker compared ways to back off. We repeated his experiment with a hundred clients.":
        "2015年，马克·布鲁克比较了几种退避方法。我们用一百个客户端重复了他的实验。<bookmark mark='a'/>不退避时有将近一百万次调用，而且永远做不完。普通的指数退避降到三千次以下，可还是永远做不完。<bookmark mark='b'/>现在加上偶然。完全抖动在上限以内随机等。等量抖动保留一半上限，其余随机。去相关抖动从上一次的等待往上长。三种都能完成，大约一千到一千八百次调用。<bookmark mark='c'/>它们之间差别很小，而且随负载变化。他的教训很简单：只退避不抖动才是错误，任何抖动都好得多。",
    # ------------------------------------------------------------------ the opening
    "This was given a name in 2021: a metastable failure.":
        "2021年，它有了名字：亚稳态故障。<bookmark mark='a'/>低负载时，系统是稳定的。高负载时它就脆弱了。还能工作，但一个触发就可能让它掉进坏状态，<bookmark mark='b'/>而坏状态会自己维持下去。<bookmark mark='c'/>循环是这样的。队列很长，所以请求超时。客户端再试一次，于是活儿比服务器能干的还多，队列就一直长。<bookmark mark='d'/>服务器一刻不停地忙着，回答那些早已放弃的人。把触发拿走，什么也不会改变。只有减少负载才能打破循环。<bookmark mark='e'/>一年后，另一个团队在许多大型服务的事故报告里发现了这个模式。那么，怎样重试才不会喂养它？",
    # ------------------------------------------------------------------ the opening
    "It's seven in the morning. Are you awake? calls a voice up the stairs. Yes! comes the answer, clear and cheerful.":
        "早上七点。有人朝楼上喊：醒了吗？醒了！回答又响亮又快活。<bookmark mark='a'/>说这话的人已经又睡着了。<bookmark mark='b'/>问题问了，答案也对，可没有人起床。<bookmark mark='c'/>当父母的都知道该怎么办。别问。听脚步声。",
    # ------------------------------------------------------------------ the opening
    "Before a new car goes on sale, its makers drive it into a wall. They do it again with a seat belt, and again with an airbag.":
        "新车上市之前，厂家会让它撞墙。系上安全带再撞一次，装上气囊又撞一次。<bookmark mark='a'/>同样的车，同样的墙，同样的速度。<bookmark mark='b'/>变的只有保护措施，所以他们知道每一样值多少。<bookmark mark='c'/>我们有一个小服务，还有三种运行它的办法。墙来了。",
    # ------------------------------------------------------------------ the opening
    "One Tuesday morning the fire bell rings, and the whole school walks out into the yard. There's no fire.":
        "一个星期二的早上，火警铃响了，全校走到操场上。并没有着火。<bookmark mark='a'/>但校长发现后门从春天起就一直锁着。<bookmark mark='b'/>大家都嫌麻烦，天还下着雨。<bookmark mark='c'/>可他们是在没人受伤的一天知道门的事的。你敢对一家公司的计算机也来这么一下吗？",
    # ------------------------------------------------------------------ the opening
    "A pan of oil catches fire on the stove. Nobody asks whose idea it was to make chips.":
        "灶上的一锅油着火了。没人会问炸薯条是谁的主意。<bookmark mark='a'/>你关掉火，盖上锅盖。<bookmark mark='b'/>过后，坐在桌边，才是提问的时候。锅盖为什么在另一个房间？警报器为什么没响？<bookmark mark='c'/>如果你一上来就冲着做饭的人吼，下一次就没人会告诉你了。",
    # ------------------------------------------------------------------ the opening
    "Somebody is crawling about under a street lamp at night, looking for their keys. Did you drop them here?":
        "夜里，有人趴在路灯下找钥匙。是掉在这里的吗？<bookmark mark='a'/>不是，掉在那边，黑的地方。可这里亮一些。<bookmark mark='b'/>这是个老笑话，可人们就是这样找计算机变慢的原因的。打开自己唯一会用的工具。<bookmark mark='c'/>一张老老实实的检查清单，比光线好更管用。",
    # ------------------------------------------------------------------ the opening
    "Where does your day go? You could write down everything, and do nothing else.":
        "你的一天都去哪儿了？你可以把每件事都记下来，那就没空做别的了。<bookmark mark='a'/>或者，闹钟在不固定的时刻响，你只记下那一刻正在做的事。<bookmark mark='b'/>记了一百条，有四十条写着手机。所以一天里大约四成的时间花在了那里。<bookmark mark='c'/>你从来没掐过表。能不能也这样去问一个程序？",
    # ------------------------------------------------------------------ the opening
    "How long do people wait for the bus? Every time you catch it, you write down how long you stood there.":
        "大家等公交要多久？每次坐车，你都记下自己站了多久。<bookmark mark='a'/>有一天，两个小时都没来车。你记了下来：一百次短的里面，有一次长的。<bookmark mark='b'/>可在那两个小时里，还有六十个人来到站台，也都在等。<bookmark mark='c'/>你的本子说公交没问题。它漏掉了谁？",
    # ------------------------------------------------------------------ the opening
    "Sunday lunch is an hour late, and everyone wants to know why.":
        "周日的午饭晚了一个小时，大家都想知道为什么。<bookmark mark='a'/>沙拉用了十分钟，酱汁十五分钟，烤肉两个小时。<bookmark mark='b'/>有人保证下次切菜快一点。一点用也没有。沙拉早就好了，一直在等烤肉。<bookmark mark='c'/>很多事同时进行的时候，只有一部分会让你迟到。是哪些？",
    # ------------------------------------------------------------------ the opening
    "You can't swim, and you come to a river. A sign says: average depth, one metre.":
        "你不会游泳，来到一条河边。牌子上写着：平均水深一米。<bookmark mark='a'/>你敢蹚过去吗？<bookmark mark='b'/>岸边的水只到脚踝。河中央有三米深。牌子上写的一点没错。<bookmark mark='c'/>大多数网站都有这样一块牌子，而有些访客，正站在河中央。",
    # ------------------------------------------------------------------ the opening
    "There's been a spare wheel in the boot of the car for nine years.":
        "车的后备厢里有一个备胎，放了九年。<bookmark mark='a'/>一个下雨的夜晚，轮胎爆了，备胎拿出来一看，也是瘪的。<bookmark mark='b'/>或者备胎没问题，可有两个轮子压上了同一片碎玻璃。<bookmark mark='c'/>所以，备用的要几个，放在哪里，上次试用又是什么时候？",
    # ------------------------------------------------------------------ the opening
    "A small café has one cook, and fifty people come in for lunch. The waiter takes every order.":
        "一家小咖啡馆只有一位厨师，午饭时来了五十个人。服务员把每一单都接了。<bookmark mark='a'/>一小时后，客人放弃离开，厨师还在给空椅子煎鸡蛋。<bookmark mark='b'/>隔壁的服务员对最后三十位说：抱歉，满了。<bookmark mark='c'/>二十个人好好吃了顿午饭。会说不，才能做成事。",
    # ------------------------------------------------------------------ the opening
    "Two people meet in a narrow corridor. Both step to the left. Both say sorry, and step to the right.":
        "两个人在狭窄的走廊里迎面相遇。都往左让。都说对不起，又都往右让。<bookmark mark='a'/>再来一遍。<bookmark mark='b'/>客气没用，动作快也没用。他们太像了。<bookmark mark='c'/>直到其中一个碰巧多等了一会儿，事情才结束。现在，把一千台计算机放进那条走廊。",
    # ------------------------------------------------------------------ the opening
    "At eight o'clock two cars bump into each other on the motorway. By half past, both have been towed away.":
        "早上八点，高速公路上两辆车撞了一下。八点半，两辆车都被拖走了。<bookmark mark='a'/>十点钟，你还堵在几公里长的车龙里，一动不动。<bookmark mark='b'/>等你终于到了那个地方，除了一点碎玻璃，什么也没有。<bookmark mark='c'/>起因早就消失了。那么，是什么让大家一直堵着？",
    # ------------------------------------------------------------------ the opening
    "A school lets you be late three times a term. Then there's a letter home.":
        "学校允许你每学期迟到三次。再迟到就给家里寄信。<bookmark mark='a'/>有个学生为了保险，每天五点起床。<bookmark mark='b'/>另一个把三次机会留给了值得的早晨。<bookmark mark='c'/>还有一个，第一周就迟到了两次。还什么事都没发生，可该有人担心了。这到底算有多糟？",
    # ------------------------------------------------------------------ the opening
    "It takes four trains to get to your grandmother's, each on time nine times out of ten.":
        "去外婆家要换四趟火车，每一趟十次里有九次准点。<bookmark mark='a'/>可四趟都顺利的机会大约只有三分之二。<bookmark mark='b'/>你上了两个闹钟。每个十天里有一天不响，两个都不响，一百天才有一次。<bookmark mark='c'/>链条每多一环就更弱，成对的却更强。那么，一个由五十个部件组成的网站呢？",
    # ------------------------------------------------------------------ the opening
    "You may only do this to real users if the damage is kept small.":
        "只有把损害控制得很小，才可以对真实用户这么做。<bookmark mark='a'/>把百分之一的用户送进实验，另外百分之一送进没有故障的对照组。其他人不受影响。<bookmark mark='b'/>现在让我们服务的三个副本崩溃一个，客户端用最简单的那种。实验组立刻丢掉三分之一的请求。<bookmark mark='c'/>事先写好的规则规定，只要实验组有一分钟没达到目标，就停止实验。虚线是它替他们省下的。<bookmark mark='d'/>它花掉的不到当月错误预算的万分之一。如果对所有人、持续我们接下来要试的整整一小时故障，同样的弱点要花掉百分之十三。假设错了，而我们很便宜地知道了。",
    # ------------------------------------------------------------------ the opening
    "How many servers will next year need? The mathematics of queues can answer.":
        "明年需要多少台服务器？排队的数学能回答。<bookmark mark='a'/>每本书要花我们的服务八十毫秒。我们希望平均等待低于二十毫秒，而且最多五分之一的请求需要等。<bookmark mark='b'/>每秒十二本书，大约是一台服务器的工作量，却需要三台，只忙百分之三十二。每秒一千本，需要九十台，忙到百分之八十九。<bookmark mark='c'/>同样的等待，大池子可以跑得更满，因为它需要的余量只随负载的平方根增长：表格最上面多两台，最下面多十台。<bookmark mark='d'/>然后加上防故障的备用，再用开放式的测试检验这个计划。",
    # ------------------------------------------------------------------ the opening
    "Here is such a list. <bookmark mark='a'/> Brendan Gregg calls it the USE method. Take every resource: processors, memory, disks, network. Ask how busy it is, how much work is queued for it, and whether it has errors. Utilisation, saturation, errors. <bookmark mark='b'/> It finds what the eye misses. This disk is only sixty percent busy, yet requests queue for it in bursts. The queue was the clue. <bookmark mark='c'/> For a service, ask three other things: how many requests, how many errors, and how long they take, as a whole distribution. That's Tom Wilkie's RED method. <bookmark mark='d'/> Google has its own version, the four golden signals: latency, traffic, errors and saturation.":
        "这就是这样一张清单。<bookmark mark='a'/>布伦丹·格雷格叫它 USE 方法。拿出每一种资源：处理器、内存、磁盘、网络。问它有多忙，有多少活儿在排队等它，有没有出错。使用率、饱和度、错误。<bookmark mark='b'/>它能找到眼睛漏掉的东西。这块磁盘只忙百分之六十，可请求一阵一阵地在排队。线索是队列。<bookmark mark='c'/>对一个服务，要问另外三样：多少请求，多少错误，花多长时间，而且要看整个分布。这是汤姆·威尔基的 RED 方法。<bookmark mark='d'/>谷歌有自己的版本，四个黄金信号：延迟、流量、错误和饱和度。",
    # ------------------------------------------------------------------ the opening
    "The deeper lesson is about who is sending.":
        "更深的教训在于是谁在发请求。<bookmark mark='a'/>在封闭系统里，用户数是固定的。每人想一秒，发一个请求，然后等。服务器变慢时，他们就等着而不发，像我们的发生器那样，所以情况不会太糟。<bookmark mark='b'/>在开放系统里，不管发生什么，请求都不断地来。<bookmark mark='c'/>忙到百分之九十二时，封闭系统82毫秒回答，开放系统132毫秒。满载时，封闭系统平均半秒，开放系统的队列则无限增长。<bookmark mark='d'/>网站有许多互不相识的用户，接近开放系统。用封闭循环来测它，你量到的世界比它真正所处的要温和。",
    # ------------------------------------------------------------------ the opening
    "Tracing every request costs too much, so keep a sample.":
        "追踪每个请求太贵，所以只留样本。<bookmark mark='a'/>可以在开头抛硬币，一百个留一个。所有服务都听同一次抛的结果。五万个模拟请求里，留下了533个，<bookmark mark='b'/>可失败的876个里只有四个，慢的四千三百个里只有五十四个。<bookmark mark='c'/>也可以在结束时再决定。留下每个错误，每个超过一百毫秒的，其余的一百个留一个。这样全都留住了，一共5584条追踪。<bookmark mark='d'/>代价是每个跨度都要在同一个地方存着，直到请求结束。",
    # ------------------------------------------------------------------ the opening
    "In 2010 Google described how it follows one request through many services. The system was called Dapper.":
        "2010年，谷歌介绍了怎样跟着一个请求穿过许多服务。这个系统叫 Dapper。<bookmark mark='a'/>每一段工作是一个跨度。它有名字、开始、结束，还有三个标识。<bookmark mark='b'/>一个由整个请求共用。一个是跨度自己的。还有一个指出是哪个跨度引起了它，所以合在一起就是一棵树。<bookmark mark='c'/>标识放在请求头里一路同行。每个服务读到它，开始自己的跨度，再往下传。<bookmark mark='d'/>跨度各自上报，过后再拼起来。如今大多数人用一套叫 OpenTelemetry 的工具来做这件事。",
    # ------------------------------------------------------------------ the opening
    "In 2019 a team at Datadog published a histogram with a promise, called DDSketch.":
        "2019年，Datadog 的一个团队发表了一种带承诺的直方图，叫 DDSketch。<bookmark mark='a'/>先选你要多准，叫做 alpha。每个桶都比上一个宽同样的倍数 gamma，等于一加 alpha 除以一减 alpha。<bookmark mark='b'/>要找某个百分位，就找到它所在的桶，用靠近桶中间的值来回答：2乘以 gamma 的i次方，除以 gamma 加一。<bookmark mark='c'/>这个回答除以真实值，总在一减 alpha 和一加 alpha 之间。<bookmark mark='d'/>所以误差是按比例的：二十毫秒中位数的百分之一，两秒尾巴的百分之一。<bookmark mark='e'/>我们的延迟填了332个桶，两个草图合并时只要把计数相加。",
    # ------------------------------------------------------------------ the opening
    "The biggest spare of all is a whole region: other buildings, other power, another network. Copies that share a cause fail together.":
        "最大的备用，是整整一个区域：另外的楼、另外的电、另外的网络。共有一个原因的副本会一起坏。<bookmark mark='a'/>三个区域分担流量，各忙百分之六十。<bookmark mark='b'/>二号区域开始不对劲。错误在上升，没人知道为什么。<bookmark mark='c'/>先别调试，先清空。把它的流量送到另外两个，它们升到百分之九十，然后在没有用户等待的时候找毛病。<bookmark mark='d'/>这需要事先备好三样。其他区域有余地。数据已经在那里，因为还没复制过去的就丢了或者卡住了。还有练习。没人演练过的撤离只是希望，不是计划。",
    # ------------------------------------------------------------------ the opening
    "The server can defend itself too.":
        "服务器也能保护自己。<bookmark mark='a'/>开始处理一个请求之前，它先看这个请求等了多久。超过半秒就丢掉，因为那个客户端马上要放弃了。说一声不，只花一次回答的五十分之一。<bookmark mark='b'/>出问题期间，它丢掉来不及服务的，其余的尽快回答，之后立刻恢复。<bookmark mark='c'/>这个想法来自路由器：判断一个队列，看里面的东西等了多久，而不是看它有多长。2015年，脸书介绍了自己这样做的服务器，队列变长时，它们先服务最新的。",
    # ------------------------------------------------------------------ the opening
    "One kind of retry makes things faster.":
        "有一种重试能让事情更快。<bookmark mark='a'/>请求发到服务器A，它碰巧停顿了。<bookmark mark='b'/>如果等一小会儿还没回音，就给服务器B发一份副本。谁先回答就用谁的，另一个取消。这叫对冲请求。<bookmark mark='c'/>在我们的模拟里，回答通常很快，但五十次里有一次碰上两百毫秒的停顿。所以第99百分位是两百毫秒。<bookmark mark='d'/>五十毫秒后对冲，降到53毫秒，请求多百分之二。二十毫秒后对冲，是25毫秒，多不到百分之四。再早的话，多出来的活儿就比尾巴缩得更快了。",
    # ------------------------------------------------------------------ the opening
    "In 2015 Marc Brooker compared ways to back off. We repeated his experiment with a hundred clients.":
        "2015年，马克·布鲁克比较了几种退避方法。我们用一百个客户端重复了他的实验。<bookmark mark='a'/>不退避时有将近一百万次调用，而且永远做不完。普通的指数退避降到三千次以下，可还是永远做不完。<bookmark mark='b'/>现在加上偶然。可以在上限以内随机等，可以保留一半上限、其余随机，也可以从上一次的等待往上长。三种都能完成，大约一千到一千八百次调用。<bookmark mark='c'/>它们之间差别很小，而且随负载变化。他的教训很简单：只退避不抖动才是错误，任何抖动都好得多。",
    # ------------------------------------------------------------------ the opening
    "A request that never comes back is worse than one that fails.":
        "一去不回的请求比失败的请求更糟。<bookmark mark='a'/>所以要设超时，比平时见过的最慢回答再长一点。还要把截止时间传下去，让后面的服务别再为已经放弃的人干活。<bookmark mark='b'/>失败的请求可以再试。但看看每一层都这么做会怎样。数据库挂了，三层中的每一层都试四次。<bookmark mark='c'/>手机上点一下，就变成对一个已经吃力的数据库的六十四次尝试。<bookmark mark='d'/>所以只在一层重试，而且只重试做两遍也安全的事。",
    # ------------------------------------------------------------------ the opening
    "This was given a name in 2021: a metastable failure.":
        "2021年，它有了名字：亚稳态故障。<bookmark mark='a'/>低负载时，系统是稳定的。高负载时它还能工作，但推一把就可能掉进坏状态，<bookmark mark='b'/>而坏状态会自己维持下去。<bookmark mark='c'/>循环是这样的。队列很长，所以请求超时。客户端再试一次，于是活儿比服务器能干的还多，队列就一直长。<bookmark mark='d'/>服务器一刻不停地忙着，回答那些早已放弃的人。把那一推拿走，什么也不会改变。只有减少负载才能打破循环。<bookmark mark='e'/>一年后，另一个团队在许多大型服务的事故报告里发现了这个模式。那么，怎样重试才不会喂养它？",
    # ------------------------------------------------------------------ the opening
    "Failures come in kinds, and each kind contains the ones before it.":
        "故障分好几种，每一种都包含前面的那些。<bookmark mark='a'/>最友善的是机器停了，而且大家都看得出来。这叫失效停止。<bookmark mark='b'/>普通的崩溃是一声不吭地停。遗漏故障丢掉一些消息，另一些又没丢。<bookmark mark='c'/>时序故障会回答，但太迟。<bookmark mark='d'/>任意故障则什么都可能做，甚至给出错误的答案。<bookmark mark='e'/>实践中最伤人的是灰色故障。它只坏一部分，时有时无，从不同的角度看还不一样。健康检查说一切正常，用户却在白等。",
    # ------------------------------------------------------------------ the opening
    "We tried five rules on this month. An incident deserves a page if it costs at least two percent of the budget.":
        "我们在这个月上试了五条规则。一次事故至少花掉预算的百分之二，才值得呼叫。<bookmark mark='a'/>十分钟内错误超过目标就呼叫，你什么都能马上抓到。你也会被吵醒二十次，有些只是花掉半个百分点的小波动。<bookmark mark='b'/>用三十六小时的窗口，小波动就安静了。但它发现得慢，故障结束后还要再响一天半。<bookmark mark='c'/>只用一个快的燃烧率，会漏掉降级和泄漏。<bookmark mark='d'/>用两个燃烧率，最慢的只开工单，三个都能抓到。但呼叫会响六个小时。<bookmark mark='e'/>所以再加一个必须同意的短窗口，故障结束半小时后警报就停了。工作手册推荐的正是最后这条。",
    # ------------------------------------------------------------------ the opening
    "When should somebody be woken up?":
        "什么时候该把人叫醒？<bookmark mark='a'/>看预算花得有多快。用错误率除以目标允许的比率，叫做燃烧率。等于一，预算正好撑三十天。<bookmark mark='b'/>等于二，十五天。等于六，五天。等于14.4，两天多一点。<bookmark mark='c'/>现在反过来。如果想知道一个月的份额f在w小时的窗口里用掉了，界限就是f乘720再除以w。<bookmark mark='d'/>谷歌的工作手册选了三档。一小时用掉百分之二，是14.4，要叫醒人。六小时百分之五，是6，也要叫醒人。三天百分之十，是1，可以等到上班时间。",
    # ------------------------------------------------------------------ the opening
    "Three terms you'll hear everywhere.":
        "有三个词到处都会听到。<bookmark mark='a'/>指标，SLI，是你测量的东西：在所有真实的请求里，有多少是好的，比如三百毫秒内给出正确回答。<bookmark mark='b'/>目标，SLO，是你给自己定的：这里是三十天内99.9%。要选用户察觉得到的东西。<bookmark mark='c'/>协议，SLA，是合同。违反了要退钱，所以它定得比目标宽松。<bookmark mark='d'/>我们合成的一个月是99.945%，达到了目标。而目标和完美之间的差距不是浪费，是用来做改动的空间。",
    # ------------------------------------------------------------------ the opening
    "It's seven in the morning. Are you awake? calls a voice up the stairs. Yes! comes the answer, clear and cheerful.":
        "早上七点。有人朝楼上喊：醒了吗？醒了！回答又响亮又快活。<bookmark mark='a'/>说这话的人已经又睡着了。<bookmark mark='b'/>问题问了，答案也对，可没有人起床。<bookmark mark='c'/>当父母的都知道该怎么办。别问。听脚步声。",
    # ------------------------------------------------------------------ the opening
    "Before a new car goes on sale, its makers drive it into a wall. They do it again with a seat belt, and again with an airbag.":
        "新车上市之前，厂家会让它撞墙。系上安全带再撞一次，装上气囊又撞一次。<bookmark mark='a'/>同样的车，同样的墙，同样的速度。<bookmark mark='b'/>变的只有保护措施，所以他们知道每一样值多少，又花多少。<bookmark mark='c'/>我们也有自己的一个小服务，还有三种保护它的办法。墙来了。",
    # ------------------------------------------------------------------ the opening
    "On an ordinary Tuesday morning the fire bell rings, and the whole school walks out into the yard. There's no fire.":
        "一个普通的星期二早上，火警铃响了，全校走到操场上。并没有着火。<bookmark mark='a'/>校长拿着秒表站在那里，发现后门从春天起就一直锁着。<bookmark mark='b'/>大家都嫌麻烦，天还下着雨。<bookmark mark='c'/>可现在他们知道门的事了，而且是在没人受伤的一天知道的。你敢对一家公司的计算机也来这么一下吗？",
    # ------------------------------------------------------------------ the opening
    "A pan of oil catches fire on the stove. Nobody asks whose idea it was to make chips.":
        "灶上的一锅油着火了。没人会问炸薯条是谁的主意。<bookmark mark='a'/>你关掉火，盖上锅盖。<bookmark mark='b'/>过后，坐在桌边，才是提问的时候。锅盖为什么在另一个房间？警报器为什么没响？<bookmark mark='c'/>如果你一上来就冲着做饭的人吼，有一件事可以肯定。下一次，没人会告诉你。",
    # ------------------------------------------------------------------ the opening
    "Somebody is crawling about under a street lamp at night, looking for their keys. Did you drop them here?":
        "夜里，有人趴在路灯下找钥匙。是掉在这里的吗？<bookmark mark='a'/>不是，掉在那边，黑的地方。可这里亮一些。<bookmark mark='b'/>这是个老笑话，可大多数人就是这样找计算机变慢的原因的。打开自己唯一会用的工具，盯着看。<bookmark mark='c'/>一张老老实实的检查清单，比光线好更管用。",
    # ------------------------------------------------------------------ the opening
    "Where does your day go? You could write down everything you do, but then you'd do nothing else.":
        "你的一天都去哪儿了？你可以把做的每件事都记下来，可那样就没空做别的了。<bookmark mark='a'/>有个省事的办法。闹钟在不固定的时刻响，你只记下那一刻正在做的事。<bookmark mark='b'/>记了一百条，有四十条写着手机。所以一天里大约四成的时间花在了那里。<bookmark mark='c'/>你从来没掐过表。能不能也这样去问一个程序？",
    # ------------------------------------------------------------------ the opening
    "You want to know how long people wait for the bus. So every time you catch it, you write down how long you stood there.":
        "你想知道大家等公交要多久。于是每次坐车，你都记下自己站了多久。<bookmark mark='a'/>有一天，两个小时都没来车。你记了下来：一百次短的里面，有一次长的。<bookmark mark='b'/>可在那两个小时里，还有六十个人来到站台，几乎每个人都等了很久。<bookmark mark='c'/>你的本子说公交没问题。它漏掉了谁？",
    # ------------------------------------------------------------------ the opening
    "Sunday lunch is an hour late, and everyone wants to know why.":
        "周日的午饭晚了一个小时，大家都想知道为什么。<bookmark mark='a'/>沙拉用了十分钟，酱汁十五分钟，烤肉两个小时。<bookmark mark='b'/>有人保证下次切菜快一点。一点用也没有。沙拉早就好了，一直在等烤肉。<bookmark mark='c'/>很多事同时进行的时候，只有一部分会让你迟到。是哪些？",
    # ------------------------------------------------------------------ the opening
    "You can't swim, and you come to a river. A sign says: average depth, one metre.":
        "你不会游泳，来到一条河边。牌子上写着：平均水深一米。<bookmark mark='a'/>你敢蹚过去吗？<bookmark mark='b'/>岸边的水只到脚踝。河中央有三米深。牌子上写的一点没错。<bookmark mark='c'/>大多数网站都有这样一块牌子，而有些访客，正站在河中央。",
    # ------------------------------------------------------------------ the opening
    "There's a spare wheel in the boot of the car. It's been there for nine years, and it makes everybody feel safe.":
        "车的后备厢里有一个备胎。放了九年，让大家都很安心。<bookmark mark='a'/>一个下雨的夜晚，轮胎爆了，备胎拿出来一看，也是瘪的。<bookmark mark='b'/>或者备胎没问题，可有两个轮子压上了同一片碎玻璃。<bookmark mark='c'/>所以光有备用的还不够。要几个，放在哪里，上次试用又是什么时候？",
    # ------------------------------------------------------------------ the opening
    "A small café has one cook, and fifty people come in for lunch. The waiter takes every order.":
        "一家小咖啡馆只有一位厨师，午饭时来了五十个人。服务员把每一单都接了。<bookmark mark='a'/>一小时后，客人放弃离开，厨师还在给空椅子煎鸡蛋。谁也没吃上。<bookmark mark='b'/>隔壁的服务员对最后三十位说：抱歉，满了。<bookmark mark='c'/>二十个人好好吃了顿午饭。会说不，才能做成事。",
    # ------------------------------------------------------------------ the opening
    "Two people meet in a narrow corridor. Both step to the left. Both say sorry, and step to the right.":
        "两个人在狭窄的走廊里迎面相遇。都往左让。都说对不起，又都往右让。<bookmark mark='a'/>再来一遍。<bookmark mark='b'/>客气没用，动作快也没用。他们太像了。<bookmark mark='c'/>直到其中一个碰巧多等了一会儿，事情才结束。现在，把一千台计算机放进那条走廊。",
    # ------------------------------------------------------------------ the opening
    "At eight o'clock two cars bump into each other on the motorway. By half past, both have been towed away.":
        "早上八点，高速公路上两辆车撞了一下。八点半，两辆车都被拖走了。<bookmark mark='a'/>十点钟，你还堵在几公里长的车龙里，一动不动。<bookmark mark='b'/>等你终于到了那个地方，什么也没有。空空的路面，一点碎玻璃。<bookmark mark='c'/>起因已经消失一个半小时了。那么，是什么让大家一直堵着？",
    # ------------------------------------------------------------------ the opening
    "A school lets you be late three times a term. The fourth time, there's a letter home.":
        "学校允许你每学期迟到三次。到第四次，就给家里寄信。<bookmark mark='a'/>有个学生从不迟到，为了保险，每天五点起床。<bookmark mark='b'/>另一个把三次机会留给了值得的早晨。<bookmark mark='c'/>还有一个，第一周就迟到了两次。还什么事都没发生，可该有人担心了。这到底算有多糟？",
    # ------------------------------------------------------------------ the opening
    "It takes four trains to get to your grandmother's, and each is on time nine times out of ten.":
        "去外婆家要换四趟火车，每一趟十次里有九次准点。<bookmark mark='a'/>你会觉得这趟旅程挺靠谱。可全程顺利的机会大约只有三分之二。<bookmark mark='b'/>前一天晚上，你上了两个闹钟。每个十天里有一天不响，两个都不响，一百天才有一次。<bookmark mark='c'/>链条每多一环就更弱，成对的却更强。那么，一个由五十个部件组成的网站呢？",
    # ------------------------------------------------------------------ s01_hook
    "Three post-mortems. <bookmark mark='a'/> In February 2017 an":
        "三份事后复盘。<bookmark mark='a'/>2017年2月，Amazon 的一名工程师运行了一条命令，要从它的存储服务 S3 的计费系统里撤下几台服务器。"
        "其中一个输入打错了。这条命令撤下了多得多的服务器，其中包括该区域内每个请求都依赖的两个子系统，而重启它们花了好几个小时。Amazon 修改了这个工具，让它缓慢地移除容量，"
        "而且永远不低于一个安全下限。<bookmark mark='b'/>2019年7月，Cloudflare 部署了一条新的防火墙规则，它的正则表达式发生了灾难性的回溯，"
        "正是第12部分警告过的那种故障。它被同时推送到每一台机器上，把每一个处理网页流量的处理器都推到了百分之100。<bookmark mark='c'/>而在2024年7月，"
        "CrowdStrike 安全传感器的一次内容更新，让它的 Windows 内核驱动程序越界读取内存。大约850万台机器崩溃，而且无法启动，直到有人逐台手工修复。"
        "<bookmark mark='d'/>这些都不是什么稀奇的事。每一次都是一项例行变更，推得太远、太快，而没有任何东西拦住它。",
    "A system is only as good as its worst hour, so reliability":
        "一个系统的好坏取决于它最糟糕的那一小时，所以可靠性是按分钟来计算的。一年有52万5960分钟。<bookmark mark='a'/>百分之99的可用性，每年允许大约三天半的停机时间。"
        "<bookmark mark='b'/>三个九允许不到9小时。<bookmark mark='c'/>四个九，不到1小时，大约每月4分钟。<bookmark mark='d'/>"
        "五个九，每年大约5分钟，比发现一个问题所需的时间还短。<bookmark mark='e'/>每多一个九，花费大约是前一个的10倍，而这一部分讲的就是如何买到它们："
        "可用性的算术、为失败准备的预算、对抗过载的防御，以及告诉你究竟发生了什么的各种仪器。",
    "This is Part 50 of Computer Science, Built. <bookmark":
        "这是计算机科学，从零搭建，第50部分。<bookmark mark='a'/>我们会把可用性串联和并联地组合起来；把可靠性变成错误预算，并推导出守护它的告警；看着重试压垮一个系统，"
        "又看着抖动把它救回来；构建断路器、舱壁和负载削减；用不会说谎的指标、追踪和剖析数据来测量；了解事故是怎样处理和研究的；最后故意破坏那项任务自己的服务，看看它能扛过什么。",
    # ------------------------------------------------------------------ s02_availability
    "Chapter one. The arithmetic of availability.":
        "第一章：可用性的算术。",
    "Availability is the fraction of time a service does its job.":
        "可用性是一个服务正常工作的时间所占的比例。工程师用几个九来计算它：<bookmark mark='a'/>九的个数，是不可用率以10为底的对数的相反数，而不可用率乘以一段时间，"
        "就是这段时间允许的停机时间。<bookmark mark='b'/>两个九，每年允许三天半；三个九，每月大约43分钟；<bookmark mark='c'/>四个九，"
        "每月4分钟，或者每周1分钟。<bookmark mark='d'/>把它看作一份预算，而不是一个承诺。在四个九下，一次需要10分钟才能回滚的糟糕部署，一下子就花掉了两个多月的预算。",
    "Part 3's switch circuits show how the parts combine. Let a":
        "第3部分的开关电路展示了各个部件如何组合。让一个闭合的开关表示一个正常运行的部件，让一盏亮着的灯表示服务正常。<bookmark mark='a'/>串联时，电流需要经过每一个开关，"
        "所以一个部件宕机，服务就宕机。如果故障相互独立，所有部件都正常的概率，就是它们可用性的乘积。10个百分之99的部件给出百分之90；50个给出百分之60。<bookmark mark='b'/>"
        "并联时，只有每个部件都宕机，服务才会宕机，所以改为把不可用率相乘。<bookmark mark='c'/>两个百分之99的部件给出四个九；三个给出六个九。<bookmark mark='d'/>"
        "所以有一条经验法则：串联时停机时间相加，并联时九的个数相加。",
    "Real systems are both at once. <bookmark mark='a'/> A":
        "真实的系统同时是两者。<bookmark mark='a'/>一个请求先经过域名服务器，然后是负载均衡器，然后是应用服务器，最后是数据库：四级串联。把每一级都复制，"
        "它就变成一个价值六个九甚至更多的并联组。<bookmark mark='b'/>现在串联定律加上了百万分之三：五个半九，每年不到2分钟。<bookmark mark='c'/>"
        "如果同样的路径每一级只用一个部件来搭，它只能达到百分之98.7，每年将近5天，主要由它最弱的部件决定，也就是那台唯一的应用服务器。<bookmark mark='d'/>"
        "复制买来了这些九，但这里的每一个数字，都假定各个部件的故障相互独立。",
    "Where does a part's availability come from? <bookmark":
        "一个部件的可用性从何而来？<bookmark mark='a'/>一个部件运行一段时间，发生故障，被修复，再次运行。这是一台模拟服务器的一年：正常运行的时段长短随机，"
        "平均一个月，也就是720小时，然后停机修复，平均2小时。<bookmark mark='b'/>在长期运行中，正常运行时间所占的比例，是平均故障间隔时间，除以它与平均修复时间之和："
        "百分之99.72，200个模拟的年份证实了这一点。<bookmark mark='c'/>这个公式有两根杠杆，而它们的价值完全相同：故障次数减半，和修复速度加倍，"
        "都会让停机时间减半。<bookmark mark='d'/>修复通常是更便宜的那一根：在10分钟内完成故障转移，相当于让故障次数减少到十二分之一。",
    "<bookmark mark='a'/> Three replicas at ninety-nine point":
        "<bookmark mark='a'/>3个副本，每个百分之99.9，如果它们的故障相互独立，就能承诺九个九。<bookmark mark='b'/>但假设每个副本的停机时间中，"
        "有一部分有一个共同原因：一次糟糕的部署、同一路供电、同一个配置文件。这个原因就是一个与整组副本串联的开关，当它断开时，每个副本都一起宕机。<bookmark mark='c'/>"
        "只要停机时间中有百分之1是共享的，这3个副本就只能给出五个九，而不是九个。百分之10时，四个九；百分之30时，三个半九。<bookmark mark='d'/>"
        "共同的部分把整体的可用性封顶在它自己的可用性上。开启这一部分的那三份事后复盘，全都属于这一类：一项变更，同时应用到所有地方。",
    # ------------------------------------------------------------------ s03_budgets
    "Chapter two. Objectives, and the budget for failing to meet":
        "第二章：目标，以及为未能达到目标准备的预算。",
    "Reliability needs three words. <bookmark mark='a'/> An":
        "可靠性需要三个词。<bookmark mark='a'/>指标，也就是服务级指标（SLI），是测量出来的东西：在有效的请求中，良好请求所占的比例，比如在300毫秒内得到正确回答的请求。"
        "<bookmark mark='b'/>目标，也就是服务级目标（SLO），是这个指标在一个时间窗口内要达到的目标值：这里是30天内百分之99.9。它是一个工程上的选择，"
        "应当是用户真正会注意到的东西。<bookmark mark='c'/>协议，也就是服务级协议（SLA），是一份带有后果的合同，违约时要退款，所以它定得比目标更宽松。"
        "<bookmark mark='d'/>在我们合成的一个月里，这个指标达到了百分之99.945。它达到了目标，而目标与完美之间的差距并不是浪费。它是做出改变的空间。",
    "The objective turns into a resource. <bookmark mark='a'/>":
        "目标变成了一种资源。<bookmark mark='a'/>错误预算就是目标所允许的不可靠程度：每1000个请求中有1个坏请求，或者相当于每月43分钟的完全中断。"
        "<bookmark mark='b'/>这是我们合成的那个月，正在花掉它。背景错误稳定地一点点流出。第8天，一次影响四分之一请求的25分钟中断，一口就吃掉了百分之14.5。"
        "第14天，一次6小时的性能下降吃掉了百分之10。从第20天起，一次缓慢的泄漏，每1000个请求只有2个错误，在3天里悄悄吃掉了将近百分之19。<bookmark mark='c'/>"
        "这个月结束时，预算花掉了百分之55。<bookmark mark='d'/>预算是交付功能的人和背着寻呼机值班的人之间的契约：只要预算还有剩余，就发布；预算用完了，"
        "就冻结有风险的上线，把精力花在可靠性上。",
    "When should the budget wake someone up? <bookmark mark='a'/>":
        "预算应该在什么时候把人叫醒？<bookmark mark='a'/>测量消耗速率：错误率除以目标所允许的错误率。消耗速率为1，恰好在30天里花完预算；消耗速率为 b，"
        "在30除以 b 天里花完。<bookmark mark='b'/>速率为2，能撑15天；为6，撑5天；为14.4，刚过2天。<bookmark mark='c'/>"
        "现在反过来。要想在一个窗口 w 之内花掉一个月预算的一个份额 f 时呼叫值班人员，阈值就是 f 乘以720小时，再除以 w。<bookmark mark='d'/>"
        "《站点可靠性工作手册》（The Site Reliability Workbook）的选择是：1小时内百分之2，给出14.4，触发呼叫；6小时内百分之5，给出6，"
        "触发呼叫；3天内百分之10，给出1，开一张在工作时间处理的工单。",
    "We scored five alerting rules from the Workbook on this":
        "我们用这个月给手册中的五条告警规则打了分，把代价至少为预算百分之2的事件，算作值得呼叫的事件。<bookmark mark='a'/>只要10分钟内的错误率超过目标就呼叫，"
        "能立刻抓住一切，但会呼叫20次，包括那些只花掉百分之0.5的小波动。<bookmark mark='b'/>36小时的窗口对小波动很安静，但发现得慢，停下来更慢："
        "中断结束后，它还要继续呼叫一天半。<bookmark mark='c'/>单一的快速消耗阈值，完全漏掉了性能下降和泄漏。<bookmark mark='d'/>"
        "两个消耗速率，再给最慢的那个配一张工单，能抓住全部三个重大事件，但6小时的窗口会让呼叫持续触发6个小时。<bookmark mark='e'/>解药是再加一个必须同时满足的短窗口："
        "告警在中断结束半小时后就停止。最后这条规则，正是手册的推荐。",
    # ------------------------------------------------------------------ s04_failure
    "Chapter three. How systems fail, and why some failures":
        "第三章：系统如何失败，以及为什么有些故障比它们的起因持续得更久。",
    "Failures come in kinds, and each kind contains the ones":
        "故障分为几类，每一类都包含它之前的那些。<bookmark mark='a'/>最友好的是失效停止：一台机器停下来，而其他所有人都能知道它停了。容错协议最喜欢它。"
        "<bookmark mark='b'/>普通的崩溃会停下来，但不会宣布。遗漏故障丢掉一些消息，而不丢另一些。<bookmark mark='c'/>时序故障会回答，"
        "但太晚了：一块慢磁盘，一次长时间的暂停。<bookmark mark='d'/>而任意故障可以做任何事，甚至发送错误的答案。<bookmark mark='e'/>"
        "在实践中伤害最大的故障是灰色的：局部的、时有时无的，而且健康检查和用户看到的样子不同，健康检查报告一切正常，用户却在超时。第十五章会回到它们。",
    "Failures spread. <bookmark mark='a'/> Five servers share a":
        "故障会蔓延。<bookmark mark='a'/>5台服务器分担一份负载，每台百分之72忙碌。<bookmark mark='b'/>一台出了故障，负载均衡器把它的那一份转给其他4台："
        "现在每台百分之90。每台幸存的服务器承担的负载，是原来的负载乘以 n，再除以 n 减 k。<bookmark mark='c'/>第二台出了故障，也许正是因为百分之90让它慢到通不过健康检查，"
        "于是剩下的3台被要求承担百分之120。<bookmark mark='d'/>它们给不出来。队列增长，它们看起来也像是死了，级联故障吞没了其余的服务器。<bookmark mark='e'/>"
        "补救办法在这一部分的后面：留出余量，让失去机器不会压垮其余的机器；以及让服务器拒绝多余的工作，而不是在它的重压下倒下。",
    'f"Now the strangest failure of all. <bookmark':
        "现在来看所有故障中最奇怪的一种。<bookmark mark='a'/>在这个模拟中，一台服务器每秒回答100个请求，而用户每秒发送80个：很宽裕。客户端在1秒后放弃一个请求。"
        "<bookmark mark='b'/>在第30秒出现一个触发因素：在10秒钟里，容量减半，就像失去一个副本，或者一次长时间的暂停让服务器停顿时那样。<bookmark mark='c'/>"
        "没有重试时，队列积压，请求超时，而在触发因素结束11秒后，服务器就赶上来了。<bookmark mark='d'/>现在让每个客户端对超时的请求立即重试，最多3次。"
        "同样的10秒钟就把它推翻了。发出的负载攀升到大约每秒{late:.0f}个请求，是用户需求的4倍，<bookmark mark='e'/>而按时得到回答的请求数降到了零，"
        "并且一直停在那里，在触发因素消失80秒之后依然如此。什么都没有坏。这个系统只是卡住了。",
    "Nathan Bronson and colleagues named this a metastable":
        "Nathan Bronson 和同事在2021年把这称为亚稳态故障。<bookmark mark='a'/>一个系统在低负载下是稳定的。在高负载下它变得脆弱：仍在工作，"
        "但一个触发因素就能把它推入一个坏状态，<bookmark mark='b'/>而这个坏状态会自我维持。<bookmark mark='c'/>这就是那个回路。队列很长，"
        "所以请求的等待超过了它们的超时时间。它们的客户端重试，于是负载超过容量，于是队列一直很长。<bookmark mark='d'/>与此同时，服务器忙个不停，做的却是那些客户端早已放弃了的工作。"
        "去掉触发因素毫无作用，因为这个回路已经不再需要它；只有削减负载才能打破它。<bookmark mark='e'/>Huang 和同事在2022年，在许多大型服务的事故报告中发现了这种模式。"
        "下一章讲的是如何重试，而不去喂养这个回路。",
    # ------------------------------------------------------------------ s05_retries
    "Chapter four. Timeouts, retries, backoff and jitter.":
        "第四章：超时、重试、退避与抖动。",
    "A request that never returns is worse than one that fails.":
        "一个永远不返回的请求，比一个失败的请求更糟。<bookmark mark='a'/>超时把无尽的等待变成一个已知的失败；根据依赖项测得的延迟来设置它，略高于它的第99.9百分位数，"
        "并把截止时间向下传递，让内层不再为已经放弃的调用者工作。<bookmark mark='b'/>失败可以重试。但看看每一层都这么做时会发生什么。数据库宕机了，三层中的每一层都尝试4次。"
        "<bookmark mark='c'/>一次点击，就变成了对一个本已吃力的数据库的64次尝试。<bookmark mark='d'/>所以只在一层重试，而且只重试那些可以安全重复的请求，"
        "用第43部分的幂等键。",
    "Retry immediately, and clients that failed together fail":
        "立即重试，一起失败的客户端就会再一起失败。<bookmark mark='a'/>这里有20个客户端，每个都需要对同一条记录做一次写入；如果另一次写入与它重叠，"
        "这次写入就失败。没有退避，它们每次都碰撞，永无止境。<bookmark mark='b'/>指数退避，依次等待1、2、4、8个单位，尝试次数少得多，但客户端仍然步调一致，"
        "等待同样的时间，又碰撞了。<bookmark mark='c'/>加上抖动，也就是在零和指数上界之间随机等待一段时间，这群客户端就散开了。白点是成功：20个全部完成，"
        "用了175次尝试。随机性打破了对称，就像1976年它为以太网做的那样。",
    "Marc Brooker compared ways to back off in 2015; we repeat":
        "Marc Brooker 在2015年比较了几种退避方式；我们用100个客户端重复他的实验。<bookmark mark='a'/>没有退避时，调用将近100万次，"
        "而客户端永远无法全部完成。普通的指数退避把调用次数削减到不到3000次，但仍然永远完成不了。<bookmark mark='b'/>完全抖动，随机等待一段不超过指数上界的时间。"
        "等量抖动保留上界的一半，把其余部分随机化。去相关抖动则从上一次的等待时间增长。三种都能完成，调用大约1000到1800次。<bookmark mark='c'/>"
        "它们之间的差别很小，而且随负载而变。教训正是 Brooker 得出的那个：不带抖动的退避才是错误；任何抖动都要好得多。",
    "Back to chapter three's metastable server. <bookmark":
        "回到第三章那台亚稳态的服务器。<bookmark mark='a'/>给它的客户端用上带完全抖动的指数退避。这没有用。退避把重试在时间上分散开，但每个超时的请求仍然最多要尝试4次，"
        "发出的负载停留在每秒300个左右。回路依然维持着。<bookmark mark='b'/>打破它的，是限制重试的次数。有了重试预算，每个客户端增加的重试，最多只能相当于它首次尝试的十分之一，"
        "用一个令牌桶来记账，就像第48部分的限流器。<bookmark mark='c'/>发出的负载只能比需求高出百分之10，队列排空，服务器在触发因素出现19秒后再次开始回答。"
        "Google 的《站点可靠性工程》一书推荐的，也是这同样的百分之10。",
    "One kind of retry makes things faster. <bookmark mark='a'/>":
        "有一种重试，能让事情变快。<bookmark mark='a'/>一个请求发给服务器 A，它恰好停顿了。<bookmark mark='b'/>如果等了一小会儿还没有回音，就再发一份给服务器 B。谁先回答就用谁的，另一个取消。这叫对冲请求。<bookmark mark='c'/>在我们的模拟里，回答通常很快，但每五十个里有一个会碰上两百毫秒的停顿。所以第99百分位是两百毫秒。<bookmark mark='d'/>五十毫秒后对冲，它降到五十三，只多出百分之二的请求。二十毫秒后对冲，它降到二十五，多出不到百分之四。再早的话，多出来的工作就比尾部缩短得更快了。",
    # ------------------------------------------------------------------ s06_defences
    "Chapter five. Breakers, bulkheads, and the art of refusing":
        "第五章：断路器、舱壁，以及拒绝工作的艺术。",
    "Michael Nygard's book Release It!, in 2007, borrowed a":
        "Michael Nygard 在2007年的书《发布！》（Release It!）里，从电工那里借来了一个装置。<bookmark mark='a'/>断路器（熔断器）位于客户端里，"
        "挡在一个依赖项的前面。闭合时，它让调用通过，并统计失败的次数。<bookmark mark='b'/>当最近的调用大多失败时，它跳闸断开：每个调用都立即失败，不用等待任何超时，"
        "也不给一个正在挣扎的依赖项增加负载。<bookmark mark='c'/>经过一段冷却时间后，它进入半开状态，放几个试探调用过去。<bookmark mark='d'/>"
        "如果它们成功，它就再次闭合；如果它们失败，它就再次断开。",
    "Here is chapter three's server again, its clients retrying":
        "又是第三章的那台服务器，它的客户端会重试3次。<bookmark mark='a'/>没有断路器时，重试把它永远困在坏状态里。<bookmark mark='b'/>"
        "现在给每个客户端一个断路器。触发因素开始2秒后，大多数调用都在失败，断路器断开，发出的负载几乎降到了零。<bookmark mark='c'/>服务器排空它的队列，"
        "试探调用成功，断路器闭合，而在触发因素结束时，服务器已经在以全速回答了。<bookmark mark='d'/>总共有9110个请求按时得到回答，而没有断路器时是2567个。",
    "The server can defend itself too. <bookmark mark='a'/>":
        "服务器也能保护自己。<bookmark mark='a'/>开始处理一个请求之前，它先看这个请求等了多久。超过半秒就扔掉，因为那个客户端马上就要放弃了。说一声不，只花一次回答的五十分之一。<bookmark mark='b'/>出问题的那段时间里，它扔掉来不及处理的，尽快回答其余的，然后马上恢复。<bookmark mark='c'/>这个想法来自路由器：判断一条队列，要看里面的东西等了多久，而不是看它有多长。2015年，Facebook 介绍了这样做的服务器，队列变长时，它们先处理最新来的。",
    "Put the six side by side. <bookmark mark='a'/> Users sent":
        "把这六种做法放在一起比较。<bookmark mark='a'/>用户在两分钟里每秒发送80个请求。立即重试，无论有没有退避，都只回答了其中略多于四分之一；重试预算在19秒后恢复，"
        "而完全不重试在11秒后恢复。<bookmark mark='b'/>负载削减和断路器从来没有卡住。<bookmark mark='c'/>有效的做法是降低负载，"
        "无论在服务器端还是在客户端，而真实的系统会把这三种结合起来。",
    "A ship's hull is divided by bulkheads, so that one leak":
        "船体被舱壁分隔开，这样一处漏水只淹没一个隔舱，而不是整条船。<bookmark mark='a'/>一个服务每秒调用 A 40次、调用 B 20次，共用一个30个线程的池；"
        "找不到空闲线程的调用会被拒绝。<bookmark mark='b'/>在第20秒，B 变慢了，每次调用2秒，而不是50毫秒，它的调用占满了线程池。<bookmark mark='c'/>"
        "于是对健康的 A 的调用也失败了：在最糟的那一秒，只有百分之28成功。<bookmark mark='d'/>把线程池分成两个各有15个线程的舱壁，A 就毫无察觉。"
        "B 只有一半的线程，情况更糟。损害留在了它开始的地方。",
    "Serving something less is better than refusing. <bookmark":
        "提供少一点的东西，好过拒绝。<bookmark mark='a'/>一个商品页面的各个部分重要性不同。当推荐系统变慢时，页面既不等待也不失败：它显示一份缓存的热门商品列表，"
        "而价格和购买按钮照常工作。<bookmark mark='b'/>过载也可以被推回它的源头：第43部分的背压给每个队列设上界，所以一个满了的队列会让生产者放慢，"
        "而不是继续增长。<bookmark mark='c'/>而当某些东西必须被拒绝时，先拒绝最不重要的。Google 的《站点可靠性工程》一书描述了给每个请求标上一个关键度，"
        "从“最关键”（critical plus）一直到“可丢弃”（sheddable），并从最低的一级开始削减。",
    # ------------------------------------------------------------------ s07_redundancy
    "Chapter six. Redundancy: how many spares, and where to put":
        "第六章：冗余：备用要多少，放在哪里。",
    "Redundancy starts with counting. <bookmark mark='a'/> A":
        "冗余从计数开始。<bookmark mark='a'/>一个服务需要10台机器的容量，而每台机器有百分之99的时间正常运行，彼此独立。如果恰好只有10台，那么只有当10台全部正常时，"
        "服务才是完整的：百分之90的时间，大约一个九。<bookmark mark='b'/>加上一台备用，也就是 N+1，它就能扛过任何单个故障：2.3个九。<bookmark mark='c'/>"
        "但机器也会被有意撤下，用于部署和维护，而在那段时间里发生的故障，就找不到备用了。所以通常的规则是 N+2，在这里是3.7个九。<bookmark mark='d'/>"
        "Jim Gray 在1985年对 Tandem 容错计算机的研究发现，造成它们大多数中断的是运维和软件，而不是硬件。要为你自己撤下的那台机器做好计划。",
    "There are two ways to keep a spare. <bookmark mark='a'/>":
        "保留备用有两种方式。<bookmark mark='a'/>主备（active-passive）：一个主节点提供服务，一个备节点跟随它的日志，随时准备接管。<bookmark mark='b'/>"
        "当主节点死掉时，必须有什么东西注意到，并提升备节点，而这段时间就是停机时间，也就是第一章的修复时间。更糟的是，备节点从来没有处理过真实的流量，所以故障转移是系统里测试得最少的路径。"
        "<bookmark mark='c'/>多活（active-active）：每一份副本始终都在提供服务，所以故障转移只是路由，每天都在演练。<bookmark mark='d'/>"
        "代价是余量。要能失去 n 个站点中的一个，每个站点的负载都必须低于它容量的 n 减1除以 n：两个站点是一半，三个站点是三分之二。这正是第三章的级联算术，反过来运行。",
    "The largest unit of redundancy is a whole region, a separate":
        "最大的冗余单位是一整个区域，也就是一组独立的建筑、电力和网络，因为正如第一章所示，共享同一个原因的副本会一起失败。<bookmark mark='a'/>三个区域分担流量，"
        "每个百分之60忙碌。<bookmark mark='b'/>区域2开始出问题：错误在上升，而且还没有人知道为什么。<bookmark mark='c'/>第一步不是调试，"
        "而是撤离：把它的流量引到另外两个区域，它们升到百分之90。之后再调试，那时已经没有用户在等待。<bookmark mark='d'/>撤离需要提前准备好三样东西："
        "其他区域里的余量；数据，已经通过第39部分的复制放在了那里，因为任何尚未复制过去的东西都会丢失或被困住；还有演练，因为一次从未排练过的撤离只是一个希望，而不是一个计划。",
    "Finally, a group that agrees. <bookmark mark='a'/> Part 38's":
        "最后，一个达成一致的群组。<bookmark mark='a'/>第38部分的 Raft，只要它的大多数节点正常就能提供服务，因为每个决定都需要多数票。5个节点能扛过两个故障；"
        "<bookmark mark='b'/>第三个故障就会失去多数派，服务也随之失去，不过已提交的东西一样都不会丢。<bookmark mark='c'/>如果节点的故障相互独立，"
        "这个群组的可用性就是超过一半节点正常的概率，也就是二项分布上的一个求和。<bookmark mark='d'/>每个节点百分之99时，3个节点给出三个半九，5个给出五个九，"
        "7个给出六个半九。每个节点百分之99.9时，5个节点给出八个九。<bookmark mark='e'/>两点提醒。偶数规模买不到任何东西：4个节点只能扛过一个故障，"
        "和3个一样。而这些九假定了独立性；第一章展示了共同原因如何给它们封顶，这就是为什么这5个节点要放在不同的可用区里。",
    # ------------------------------------------------------------------ s08_metrics
    "Chapter seven. Metrics, and why averages lie.":
        "第七章：指标，以及平均值为什么会说谎。",
    "Prometheus, begun at SoundCloud in 2012, stores three kinds":
        "Prometheus 于2012年在 SoundCloud 起步，它存储三种指标。<bookmark mark='a'/>计数器只增不减：请求、错误、字节。你画出的是它的速率，"
        "这能扛过一次漏掉的读数，也能扛过一次把它清零的重启。<bookmark mark='b'/>计量器（gauge）可增可减：队列长度、正在使用的内存。<bookmark mark='c'/>"
        "直方图把观测值计入各个桶：小于10毫秒、小于25毫秒、小于50毫秒。桶可以相加，跨服务器，也跨时间，而这一点后来证明很重要。",
    "Here are two hundred thousand simulated latencies, on":
        "这是20万个模拟的延迟，画在对数坐标轴上。大多数大约需要20毫秒；每20个中有1个缓存未命中；每200个中有1个落入重尾。<bookmark mark='a'/>"
        "平均值是30毫秒，这是几乎没有哪个请求会有的延迟。<bookmark mark='b'/>中位数是20.5毫秒，是一个典型请求看到的延迟。<bookmark mark='c'/>"
        "第99百分位数是177毫秒，第99.9百分位数是834毫秒，而最慢的那个用了104秒。<bookmark mark='d'/>而且对用户来说，尾部并不罕见：一个发出100个请求的页面，"
        "每100次中有63次会碰上一个超过第99百分位数的请求，正如 Dean 和 Barroso 指出的那样。",
    "Now ten servers, one of them four times slower than the":
        "现在有10台服务器，其中一台比其他的慢4倍。<bookmark mark='a'/>每台报告自己的第99百分位数：9台大约是175毫秒，慢的那台是719毫秒。<bookmark mark='b'/>"
        "一块把它们取平均的仪表盘显示230毫秒。<bookmark mark='c'/>但整个机群所有请求真正的第99百分位数是270毫秒。百分位数不能取平均。<bookmark mark='d'/>"
        "分布却能合并：把各台服务器的直方图逐桶相加，再读出分位数：268毫秒，在草图百分之1的误差之内。",
    "In 2019 Charles Masson, Jee Rim and Homin Lee, at Datadog,":
        "2019年，Datadog 的 Charles Masson、Jee Rim 和 Homin Lee 发表了一种带保证的草图，DDSketch。<bookmark mark='a'/>"
        "选定一个相对精度 alpha。桶的边界是 gamma 的幂，gamma 等于1加 alpha，除以1减 alpha，所以桶按几何级数增长。<bookmark mark='b'/>"
        "要回答一个分位数，就找到包含那个秩的桶，返回2乘以 gamma 的 i 次方，再除以 gamma 加1。<bookmark mark='c'/>对那个桶里的任何值，"
        "答案除以这个值，都落在1减 alpha 和1加 alpha 之间。<bookmark mark='d'/>所以误差是相对的：是20毫秒中位数的百分之1，也是2秒尾部的百分之1。"
        "<bookmark mark='e'/>在百分之1的精度下，这些延迟填满了332个桶，而草图通过把计数相加来合并。",
    "Four summaries of the same latencies. <bookmark mark='a'/>":
        "同一批延迟的四种概括。<bookmark mark='a'/>DDSketch 在各处都保持在它的百分之1以内。Gil Tene 的 HdrHistogram 采用对数线性布局，"
        "把每个2的幂分成128份，做得还要更好，用的桶是它的3倍。<bookmark mark='b'/>第46部分的 KLL 在中位数处很准确，但在第99.9百分位数处偏差将近一半："
        "它界定的是秩上的误差，而在重尾里，相邻的秩在数值上相距很远。<bookmark mark='c'/>一个1000个元素的随机样本，几乎完全没有包含尾部。",
    "One more cost. <bookmark mark='a'/> Every distinct":
        "还有一项代价。<bookmark mark='a'/>标签值的每一种不同组合，都是一条单独的时间序列，单独存储，单独索引。<bookmark mark='b'/>"
        "5种请求方法、8种状态码、40条路由和200个实例，让一个指标产生32万条序列。<bookmark mark='c'/>再加上一个用户标识符，有100万个用户，"
        "它就变成了3200亿条。<bookmark mark='d'/>所以要让标签值少而有界；关于单个请求的细节，属于日志和追踪，也就是下一章。",
    # ------------------------------------------------------------------ s09_traces
    "Chapter eight. Logs and traces: following one request":
        "第八章：日志与追踪：跟随一个请求穿过许多服务。",
    "Logs come first. <bookmark mark='a'/> A line of prose is":
        "先说日志。<bookmark mark='a'/>一行散文式的文字容易写，却难以使用。要按路由统计失败，就得有人写一个正则表达式，而消息的措辞一改，它就坏了。<bookmark mark='b'/>"
        "结构化日志把同样的事件写成一些命名的字段。<bookmark mark='c'/>这样，问题就变成了对第46部分只追加的流的查询：按路由和区域统计错误，并给出它们的第99百分位数。"
        "<bookmark mark='d'/>有一个字段最重要：追踪标识符。它把一个请求在它触及的每一个服务里写下的每一行都连接起来。",
    "In 2010 Benjamin Sigelman and colleagues described Dapper,":
        "2010年，Benjamin Sigelman 和同事描述了 Google 的追踪系统 Dapper。<bookmark mark='a'/>一个用户请求穿过许多服务，"
        "而每个工作单元都成为一个跨度（span）：一个名字、一个开始和一个结束，以及三个标识符。<bookmark mark='b'/>追踪标识符由这个请求的每个跨度共享。"
        "跨度标识符是这个跨度自己的。父标识符指明引起它的那个跨度，所以这些跨度构成一棵树。<bookmark mark='c'/>这些标识符放在一个请求头里，随请求一起传递，"
        "W3C 的 Trace Context 标准把这个头叫作 traceparent。每个服务读取它，开始一个子跨度，再把这个头传下去。<bookmark mark='d'/>"
        "跨度被分别上报，之后再按追踪标识符连接起来。2019年成立的 OpenTelemetry，是今天做这一切的通用工具包。",
    "Here is one trace from our simulator, drawn as a waterfall:":
        "这是我们的模拟器生成的一条追踪，画成瀑布图：时间向右延伸，每个跨度缩进在它的父跨度下面。<bookmark mark='a'/>前端开始，先检查身份认证。<bookmark mark='b'/>"
        "然后它同时调用商品目录和推荐系统，而它们各自又依次调用自己的依赖项：一个缓存，然后一个数据库；特征，然后一个模型。<bookmark mark='c'/>两者都回答之后，"
        "它渲染页面。整个请求用了32.6毫秒。<bookmark mark='d'/>如果它必须更快，力气应该花在哪里？",
    "The answer is the critical path: the chain of work the end":
        "答案是关键路径：结束时刻一直在等待的那条工作链。<bookmark mark='a'/>从结束处往回走：前端在等渲染，渲染在等推荐系统，推荐系统在等它的模型，模型在等特征，"
        "就这样一路回到身份认证。<bookmark mark='b'/>它是这条追踪的工作所构成的有向无环图中的最长路径，就像在第19部分里那样。沿着它，模型占12.6毫秒，"
        "渲染占6毫秒，特征占5.8毫秒。<bookmark mark='c'/>商品目录和它的数据库不在这条路径上。数据库要花12.5毫秒，然而让它变快什么也省不下。商品目录有7.3毫秒的松弛时间："
        "从模型上削掉比这更多的时间，商品目录就会反过来成为关键。",
    "Tracing every request costs too much, so traces are sampled.":
        "追踪每个请求代价太高，所以要对追踪采样。<bookmark mark='a'/>头部采样在第一个跨度就做出决定，用一枚每100条追踪保留1条的硬币，而这个决定随上下文传递，"
        "所以每个服务保留的是同样的追踪。在5万个模拟请求中，它保留了533条，<bookmark mark='b'/>但在失败的876个请求中只保留了4条，在4300个慢请求中只保留了54条。"
        "<bookmark mark='c'/>尾部采样在追踪结束时才做决定：保留每一个错误、每一条超过100毫秒的追踪，以及其余追踪中的百分之1。这样就把它们全都保留了下来，"
        "一共5584条追踪。<bookmark mark='d'/>代价是：每个跨度都要缓存起来，直到它的追踪结束，缓存在一个通过对追踪标识符做哈希来选出的收集器上，又是第39部分。",
    # ------------------------------------------------------------------ s10_omission
    "Chapter nine. Coordinated omission: how a load test can hide":
        "第九章：协调遗漏：一次负载测试，怎样把它本来要测量的那个尾部藏起来。",
    "Here is a load test. <bookmark mark='a'/> A generator is":
        "这是一次负载测试。<bookmark mark='a'/>一个生成器本应每秒向一台服务器发送100个请求，这台服务器在1毫秒内回答，只不过每隔40秒，它会冻结4秒，"
        "就像一次长时间的垃圾回收暂停。<bookmark mark='b'/>这个生成器是一个闭环：它发送一个请求，等待回答，然后发送下一个。<bookmark mark='c'/>"
        "当服务器冻结时，一个请求等了4秒，而那只是一个样本。<bookmark mark='d'/>但在那4秒里，生成器本应发送400个请求。它在等待，一个都没有发送，"
        "所以一个都没有被测量。生成器与服务器协调了起来，共同对付这次测量。<bookmark mark='e'/>在200秒里，本应发出2万个请求，记录下来的是1万8005个。"
        "被跳过的那1995个，恰恰就是本来会等待的那些。",
    "Compare what the generator reported with the truth, measured":
        "把生成器报告的结果与真相比较，真相是从每个请求本应被发送的时刻开始测量的。<bookmark mark='a'/>闭环说中位数是1毫秒，第90、第99，甚至第99.9百分位数也都是。"
        "只有最大值，4秒，暗示了问题，而最大值很容易被当作偶然现象而忽略。<bookmark mark='b'/>但服务器有十分之一的时间处于冻结状态，所以本应发出的请求中，"
        "大约十分之一不得不等待。真正的第90百分位数是400毫秒；第99百分位数是3.6秒。<bookmark mark='c'/>就连平均值也大了100倍：223毫秒，"
        "对2毫秒。一个只读第一列的团队，会交付一个让用户等上好几秒的服务。",
    "Look at one freeze through the requests' eyes. <bookmark":
        "从请求的视角来看一次冻结。<bookmark mark='a'/>闭环只有一个点：一个等了4秒的请求。<bookmark mark='b'/>一个在冻结开始1秒后本应发出的请求，"
        "要等大约3秒；一个在快结束时本应发出的请求只等一会儿，然后积压的请求以每个1毫秒的速度排空。真实的等待时间构成一道斜坡，从4秒降到1毫秒，而红色区域就是这次测试从未看到的部分。"
        "<bookmark mark='c'/>Azul Systems 的 Gil Tene 把这称为协调遗漏。<bookmark mark='d'/>解药是在固定的时刻发送，"
        "不管上一个回复到没到，也就是开环，就像他的负载生成器 wrk2 那样；或者从每个样本预定的开始时间来计算它，这是他的 HdrHistogram 库可以做的一种校正。",
    "The deeper lesson is about the shape of the load. In 2006":
        "更深的教训在于负载的形态。2006年，Bianca Schroeder、Adam Wierman 和 Mor Harchol-Balter 把他们关于这个问题的论文称为一个警世故事。"
        "<bookmark mark='a'/>在封闭系统中，固定数量的用户每人思考1秒，发送一个请求，然后等待它。响应时间保持有界，因为当服务器变慢时，用户就等待而不是发送，"
        "正如我们的生成器那样。<bookmark mark='b'/>在开放系统中，无论发生什么，请求都会到达，而第31部分的队列给出了同样吞吐量下的响应时间。<bookmark mark='c'/>"
        "在百分之92的忙碌程度下，封闭系统在82毫秒内回答，开放系统在132毫秒内回答。在满负载下，封闭系统的平均值是半秒，而开放系统的队列无限增长。<bookmark mark='d'/>"
        "一个网络服务面对的是许多独立的用户，接近开放系统。用闭环去测试它，你测到的是一个比它所处的世界更温和的世界。",
    # ------------------------------------------------------------------ s11_profiling
    "Chapter ten. Profiling: finding where the time goes, and":
        "第十章：性能剖析：找出时间花在哪里，并把它画成火焰图。",
    "A sampling profiler does not trace every step. Now and then":
        "采样剖析器并不跟踪每一步。它时不时地打断程序，问它在哪里。<bookmark mark='a'/>Pebble 在一部小说的2万个字节上运行那项任务的第0版：630万条指令。"
        "每到第997条指令，剖析器就读一次程序计数器，997是一个素数，这样它就不会和某个循环同步。<bookmark mark='b'/>它把这个地址映射到它所在的例程，"
        "再把这个例程映射到它的调用者：main，然后是 word，然后是 scan。<bookmark mark='c'/>统计这些栈，就得到一份包含6311个样本的折叠剖析数据，"
        "其中超过五分之四落在 scan 和 next 里，也就是遍历那张表的循环。",
    "How far can a count of samples be trusted? <bookmark":
        "一组样本计数有多可信？<bookmark mark='a'/>每个样本以某个概率 p 落在一个例程里，所以计数服从二项分布：从 n 个样本得到的一个份额，其标准误差是 p 乘以1减 p、"
        "再除以 n 的平方根。<bookmark mark='b'/>模拟器还精确地统计了每一条指令。scan 的采样结果是百分之42.8，上下浮动0.6；精确值是百分之43.5。"
        "<bookmark mark='c'/>除了一行之外，每一行的偏差都不超过两个标准误差，而那一行也只是略超过两个，这大约正是二项分布在这么多行上会给出的结果。<bookmark mark='d'/>"
        "误差只按 n 的平方根分之一缩小：要让它减半，样本得多4倍。而一个耗时不到一个样本的例程可能会消失：打印数字的例程运行了将近1400条指令，却从来没有被采样到。",
    "In 2011 Brendan Gregg found a way to see a profile at a":
        "2011年，Brendan Gregg 找到了一种一眼看清剖析数据的方法：火焰图。<bookmark mark='a'/>每个方框是一个栈帧，它的宽度等于栈上有这个栈帧的样本所占的份额。"
        "<bookmark mark='b'/>调用者位于被调用者的下方，所以顶部边缘就是处理器实际所在的位置。<bookmark mark='c'/>从左到右是按字母顺序，"
        "而不是按时间，所以相同的栈会合并。<bookmark mark='d'/>从底部开始读我们的图。word 占全部样本的百分之94.5。在它上面，scan 和 next 占百分之82，"
        "而比较字母的 cmp 占了其余的大部分。那项任务对每一个词，都要逐项遍历它的表。<bookmark mark='e'/>剖析数据并没有说让这个循环更快。它说的是不要循环："
        "第17部分的哈希表一次探查就能找到一个词。",
    "The same idea works one layer down. <bookmark mark='a'/>":
        "同样的思想在下一层也行得通。<bookmark mark='a'/>这里，一个按处理器时间每秒触发1000次的定时器信号，对模拟器本身的 Python 栈进行采样。"
        "<bookmark mark='b'/>百分之60的样本落在 step 里：用 Python 取出、分派并执行每一条指令。内存读取占百分之15，已译码指令的缓存占百分之12。"
        "<bookmark mark='c'/>客户程序的剖析数据告诉那项任务的作者去改变算法。这一份则告诉模拟器的作者，解释器慢在哪里。",
    "A profiler that samples the processor sees only time spent":
        "一个对处理器采样的剖析器，只能看到花在运行上的时间。<bookmark mark='a'/>真实的请求还会等待：等磁盘、等锁、等来自网络的回复。<bookmark mark='b'/>"
        "定时器样本只落在线程正在运行的地方，所以一个卡在锁后面的请求，看起来可能是空闲的。<bookmark mark='c'/>离 CPU（off-CPU）分析能抓住其余的部分。"
        "每当调度器把一个线程换出，就记录下它的栈，而当它再次运行时，把离开的这段时间记到那个栈上。在 CPU 上的时间加上离开 CPU 的时间，就是墙上时钟时间。<bookmark mark='d'/>"
        "第31部分的 eBPF 让这件事变得很便宜：一个挂在调度器跟踪点上、经过验证的小程序，在内核里把等待时间加总，只有总数才会到达用户空间。",
    # ------------------------------------------------------------------ s12_method
    "Chapter eleven. Performance as a method: where to look":
        "第十一章：作为方法的性能：先看哪里，买多少容量，以及怎样注意到系统变慢了。",
    "Faced with a slow system, the worst method is to look":
        "面对一个很慢的系统，最糟糕的方法是哪里的工具你碰巧熟悉，就去看哪里。<bookmark mark='a'/>Brendan Gregg 的 USE 方法则是一份检查清单。"
        "对每一种资源，处理器、内存、磁盘和网络，检查利用率，也就是它忙碌的时间所占的比例；饱和度，也就是排着队、它还接不下的工作；以及错误。<bookmark mark='b'/>"
        "逐项检查清单，能发现眼睛漏掉的东西。这里磁盘只有百分之60的时间在忙，然而请求却一阵一阵地为它排队。线索是饱和度，而不是利用率。<bookmark mark='c'/>"
        "对于服务，Tom Wilkie 的 RED 方法要求看请求的速率、错误和持续时间，持续时间要看分布，正如第七章所坚持的那样。<bookmark mark='d'/>"
        "Google 的《站点可靠性工程》一书把它的版本称为四个黄金信号：延迟、流量、错误和饱和度。",
    "For code that computes, the first question is which resource":
        "对于做计算的代码，第一个问题是哪种资源是限制，而第9部分的屋顶线模型在一张图上回答了它。<bookmark mark='a'/>Samuel Williams、"
        "Andrew Waterman 和 David Patterson 在2009年画出了它。横轴是一个内核从内存每取一个字节所做的运算量；纵轴是它能达到的每秒运算次数。"
        "有两道屋顶给它封顶：内存带宽的斜坡，和峰值运算能力的平线。<bookmark mark='b'/>一次表扫描每个字节只做很少的运算，位于斜坡之下。更快的处理器对它毫无帮助；"
        "用第9部分的缓存和分块来搬运更少的字节，才是一切。<bookmark mark='c'/>分块矩阵乘法位于平坦的屋顶之下，在那里只有更多的运算能力才有帮助，那是《人工智能，"
        "从零搭建》第17部分的加速器的领地。先测量一个程序位于哪里，再决定要改变什么。",
    "Capacity planning asks how many servers next year's load":
        "容量规划问的是，明年的负载需要多少台服务器，而排队论给出了回答。<bookmark mark='a'/>那项任务的服务处理每本书要80毫秒，而我们希望平均等待时间低于20毫秒，"
        "并且最多每5个请求中有1个需要等待。<bookmark mark='b'/>每秒12本书，大约是一台服务器的工作量，第45部分的 Erlang 公式要求3台服务器，"
        "忙碌程度只有百分之32。每秒1000本时，它要求90台，百分之89忙碌。<bookmark mark='c'/>在同样的等待时间下，更大的服务器池能跑得更满，因为它们需要的备用容量只按负载的平方根增长："
        "表格顶部多出2台备用服务器，底部多出10台。<bookmark mark='d'/>然后再加上第六章为应对故障而准备的备用，并用一次开环负载测试来检验这份计划，"
        "否则第九章的那种错觉会美化它。",
    "Last, regressions. A team wants to know the day its code got":
        "最后是性能回退。一个团队想知道它的代码是哪一天变慢的，而不是哪个月。<bookmark mark='a'/>这里有80次提交，每次都运行一遍基准测试。每次运行的波动大约是百分之2，"
        "而从第52次提交起，代码慢了百分之3。<bookmark mark='b'/>一条朴素的规则，只要某次运行比上一次慢百分之5，就发出告警。它触发了5次。其中4次是噪声，"
        "而真正的那一次看起来和它们没有任何区别。<bookmark mark='c'/>变点检测问的是，在哪里做一次切分，能最好地把这个序列分成均值不同的两段。它的回答是第52次提交："
        "从1.000到1.032。<bookmark mark='d'/>那是运气吗？把测量值打乱，再搜索一遍。在2000次打乱中，没有一次切分得这么好。MongoDB 的工程师在2020年描述了在持续集成中对他们的基准测试运行"
        "这类检验。",
    # ------------------------------------------------------------------ s13_incidents
    "Chapter twelve. Incidents: what people do while a system is":
        "第十二章：事故：系统坏掉时人们做些什么，以及他们事后学到了什么。",
    "Here is an incident, as it typically unfolds. <bookmark":
        "这是一次事故，它通常是这样展开的。<bookmark mark='a'/>一项变更上线，两分钟后错误开始出现。Google 的《站点可靠性工程》一书报告说，它大约百分之70的中断来自对线上系统的变更。"
        "<bookmark mark='b'/>第二章的快速消耗告警呼叫值班工程师，他确认告警，看到用户受到了影响，于是宣布进入事故状态：现在由一个指定的人负责，并且通知客户。"
        "<bookmark mark='c'/>首要目标不是弄懂这个缺陷，而是止住伤害，通常的办法是撤销那项变更。这里，回滚在第34分钟结束了它。<bookmark mark='d'/>"
        "跨事故追踪的有两个时间间隔：检测时间和缓解时间。根本原因可以等到第二天，那时谁都不着急。",
    "The roles come from firefighting: Google's book adapts the":
        "这些角色来自消防：Google 的那本书改编了事故指挥系统（Incident Command System），它是美国的野火扑救队伍在20世纪70年代发展出来的。"
        "<bookmark mark='a'/>处在中心的是事故指挥官，他掌握全局，做出决定，分派工作，而且刻意不去调试。<bookmark mark='b'/>运维负责人是唯一改动系统的人，"
        "这样就不会有两个人争夺它。<bookmark mark='c'/>沟通负责人按固定的时间表更新状态页，并通知相关方，这样就没有人去打断操作人员来询问。计划负责人记录尝试过什么，"
        "并安排交接。<bookmark mark='d'/>这些角色是帽子，而不是军衔：在一次小事故里，一个人会戴好几顶。",
    "Afterwards comes the post-mortem: a written account of what":
        "之后是事后复盘：一份书面记录，写明发生了什么，以及什么会改变。<bookmark mark='a'/>Google 的模板包含一份摘要；影响，以用户数、分钟数和错误预算来计；"
        "一条时间线；促成因素；哪些做得好，哪些出了错；<bookmark mark='b'/>还有一节许多团队认为最有用：我们在哪里走了运。<bookmark mark='c'/>"
        "它是不追责的。惩罚那个敲下命令的人，下一个人就会隐藏自己的错误，而组织就不再学习。<bookmark mark='d'/>John Allspaw 在2012年写到 Etsy 的做法时，"
        "问的不是谁犯了错，而是在当时、以他们当时所知道的，这个操作为什么显得合理。<bookmark mark='e'/>而每个行动项都有一个负责人和一个日期。",
    "Why do incidents happen in systems built by careful people?":
        "为什么在细心的人建造的系统里还会发生事故？研究人为差错的心理学家 James Reason 给出了一幅图景：瑞士奶酪模型。<bookmark mark='a'/>"
        "每一道防御都是一片带孔的奶酪，而这些孔会移动。只有当它们排成一线时，伤害才能穿过去。<bookmark mark='b'/>拿这一部分开头的 S3 中断来说。触发因素是一个打错的输入，"
        "但那个工具也允许移除太多的容量，而且太快。<bookmark mark='c'/>被移除的子系统在较大的区域里已经好多年没有完整重启过了，所以恢复很慢。而 Amazon 的状态页起初无法显示这个问题，"
        "因为它本身依赖于 S3。<bookmark mark='d'/>四个孔，排成了一线。责怪打字的人，只堵上了其中一个。",
    "In 1998 Richard Cook, a physician who studied safety in":
        "1998年，研究医疗安全的医生 Richard Cook 写了一篇短文，题为《复杂系统如何失败》（How Complex Systems Fail）。<bookmark mark='a'/>"
        "复杂系统在降级模式下运行，总有某处有某样东西是坏的。<bookmark mark='b'/>所以灾难需要几个故障同时发生：又是瑞士奶酪。<bookmark mark='c'/>"
        "因此，单一的根本原因，是一个借助事后之明讲出来的故事，<bookmark mark='d'/>而事后之明让每一个错误都显得显而易见。<bookmark mark='e'/>"
        "运行系统的人不是它的薄弱环节，而是创造出它的安全的那个善于适应的部分，而这大多不为人所见。<bookmark mark='f'/>而每一次变更，哪怕是一次修复，"
        "都会引入新的失败形式。",
    # ------------------------------------------------------------------ s14_chaos
    "Chapter thirteen. Chaos engineering: breaking a system on":
        "第十三章：混沌工程：在世界替你动手之前，故意破坏一个系统。",
    "When Netflix moved its streaming service onto Amazon's":
        "当 Netflix 把它的流媒体服务迁到 Amazon 的云上时，它的工程师接受了任何机器都可能随时消失这一事实，并决定确保他们的服务也相信这一点。<bookmark mark='a'/>"
        "他们写了 Chaos Monkey，一个在生产环境里随机挑选实例并终止它们的程序。<bookmark mark='b'/>它在工作时间运行，那时必须做出响应的工程师都坐在工位上。"
        "一个经不起失去一台机器的服务，会在某个星期二的下午被发现，而不是在凌晨三点。<bookmark mark='c'/>2011年，Netflix 描述了一整支猿猴军团（Simian Army）。"
        "Latency Monkey 加入延迟，Chaos Gorilla 撤下整整一个可用区，迫使流量转移到其他可用区。后来，Chaos Kong 演练了整个区域的撤离。",
    "In 2016 Ali Basiri and his colleagues at Netflix set out the":
        "2016年，Netflix 的 Ali Basiri 和同事把这门学科阐述为一种科学方法。<bookmark mark='a'/>第一，定义稳态：一个用户能感受到的可测量的输出，"
        "而不是某个内部的计量值。Netflix 用的是每秒开始播放的流的数目。<bookmark mark='b'/>第二，提出一个假设：实验组中的稳态会与对照组中的稳态相同。"
        "<bookmark mark='c'/>第三，注入真实世界会产生的事件：机器崩溃、网络分区、回复变慢、糟糕的部署、突如其来的负载。<bookmark mark='d'/>"
        "第四，寻找两组之间的差异。如果没有差异，信心就增加。如果有差异，你就在用户之前发现了一个弱点。<bookmark mark='e'/>而且要在生产环境里做，因为只有生产环境才有生产环境的流量；"
        "还要持续地做，因为系统每天都在变。",
    "Experimenting in production is responsible only if the":
        "只有当损害有界时，在生产环境里做实验才是负责任的，所以实践者公布的原则加上了第五条规则：把爆炸半径减到最小。<bookmark mark='a'/>把一小部分用户，"
        "比如百分之1，导向实验组，再把另外百分之1导向一个没有故障的对照组。其他所有人都不受影响。<bookmark mark='b'/>现在，在第十四章的那个朴素客户端下，"
        "让那项任务的服务的3个副本之一崩溃。实验组立刻失去了三分之一的请求。<bookmark mark='c'/>一条在开始前就写好的中止规则，一旦这个组有一分钟没有达到目标，"
        "就停止实验。虚线就是它为他们免去的损失。<bookmark mark='d'/>这次实验花掉的错误预算，不到这个月的万分之一。如果不加限制，在全部流量上经历第十四章那一小时的故障，"
        "同样的弱点要花掉百分之13。这个假设被推翻了，而且代价很小。",
    "How is a fault injected? <bookmark mark='a'/> A crash is the":
        "故障是怎样注入的？<bookmark mark='a'/>崩溃是最容易的：杀死进程，或者终止机器，连接就会立刻被拒绝。<bookmark mark='b'/>网络分区是一条悄悄丢弃数据包的防火墙规则，"
        "所以调用者什么也听不到，只能等到它的超时。<bookmark mark='c'/>变慢则由 Linux 的网络模拟器在内核的排队层里加入：这就是第三章的灰色故障。"
        "我们的模拟器对这三种都做了建模。<bookmark mark='d'/>对于第38部分的 Raft 集群，假设要更强，因为共识承诺得更多。让领导者崩溃：在几个选举超时之内选出一个新的领导者，"
        "而且已提交的东西一样都不丢。把领导者隔离在少数派里：它什么都提交不了，而多数派照常运行。让5个节点中的两个跟随者崩溃：完全没有停顿。<bookmark mark='e'/>"
        "在运行之前写下来，每一个都是一个可能失败的断言。第十四章会运行这两个实验。",
    # ------------------------------------------------------------------ s15_job
    "Chapter fourteen. The Job's service, broken on purpose.":
        "第十四章：那项任务的服务，被故意破坏。",
    "The Job's counting service runs as three replicas, and":
        "那项任务的计数服务以3个副本运行，客户端把请求分散到它们上面。<bookmark mark='a'/>一次混沌实验从关于稳态的一个假设开始，用用户关心的语言来表述："
        "百分之99.9的请求在300毫秒内得到正确的回答。<bookmark mark='b'/>然后，在模拟的一小时里，我们来破坏东西。第10分钟，第一个计数器崩溃，"
        "到它的连接立刻被拒绝。第25分钟，第二个被一次网络分区隔断，所以发往它的请求就这么消失了。而在第40分钟，第三个变慢了10倍，这是健康检查常常漏掉的灰色故障。<bookmark mark='c'/>"
        "我们用三种客户端把这一小时跑三遍：一个朴素的客户端；一个带有超时，并在另一个副本上重试一次的客户端；还有一个，在连续5次失败后还会剔除那个副本，并在100毫秒后对慢请求发出对冲。",
    'f"Here is the share of requests that met the':
        "这是每分钟达到目标的请求所占的份额。<bookmark mark='a'/>每当一个副本崩溃或被隔断，朴素的客户端就失去三分之一的请求，因为每3个请求中有1个发往它；"
        "而在一个副本变慢时，失去大约百分之{100 * (1 - n['slow']):.0f}。在这一小时里，它保住了百分之{100 * c['runs']['naive']['good']:.1f}。"
        "<bookmark mark='b'/>一次超时，再到别处重试一次，几乎挽回了一切：百分之{100 * c['runs']['timeouts and retry']['good']:.2f}，"
        "刚好高于目标。没达标的，是那些等完超时、然后又碰上一个慢回复的请求。<bookmark mark='c'/>剔除和对冲补上了这个缺口：生病的副本在几秒之内就退出轮转，"
        "而少数几个慢回复则被一份拷贝赛过。这一小时里没有一个请求没达标。代价在下一张图里。",
    'f"Count the hour against the month':
        "把这一小时记到这个月的错误预算上，预算是一个月请求量的千分之一。<bookmark mark='a'/>朴素的客户端在一小时的故障里，烧掉了整个月预算的百分之{100 * nv['budget_share']:.0f}。"
        "<bookmark mark='b'/>重试用掉了百分之{100 * c['runs']['timeouts and retry']['budget_share']:.2f}，"
        "代价是多出百分之{100 * c['runs']['timeouts and retry']['extra_load']:.0f}的请求，因为每一个超时或被拒绝的请求都发送了两次。"
        "<bookmark mark='c'/>剔除减少了重试，因为坏掉的副本不再接收流量，所以最好的客户端也是两者中更便宜的那个：额外的请求只有百分之{100 * c['runs']['retry, ejection and hedging']['extra_load']:.1f}。"
        "<bookmark mark='d'/>这就是错误预算的用途：它把可靠性从一种感觉变成一个你可以花费的数字，并让你能给每一种防御定价。",
    "Chaos experiments are just as useful on consensus. <bookmark":
        "混沌实验对共识同样有用。<bookmark mark='a'/>这是第38部分那个5节点的 Raft 集群，每秒接收20条客户端命令，以及每一秒的命令中最终被提交的份额。"
        "<bookmark mark='b'/>当我们让领导者崩溃时，会出现一个不到一秒的下凹：先是选举超时，然后是一次投票。把领导者隔离在少数派里，又造成一次下凹。让两个跟随者崩溃则毫无代价，"
        "因为5个中的3个仍然是多数派。<bookmark mark='c'/>而在整个过程中，安全性检查器没有发现任何违规：没有一条已提交的命令丢失或被重新排序。这个集群用一点点可用性换来了一致性，"
        "正如第38部分承诺的那样。",
    'f"The ledger gets row nineteen, and for once the':
        "账本添上第19行，而这一次，这一行讲的不是更快。<bookmark mark='a'/>当服务的42个工作进程中有一个慢了10倍时，30本书在不对冲的情况下大约需要{j['unhedged_seconds']:.2f}秒，"
        "因为其中通常有一本会落到那个慢的工作进程上；而在240毫秒后发出对冲时，需要{j['seconds']:.2f}秒。<bookmark mark='b'/>这比不带对冲的健康服务还要稍快一点，"
        "因为对冲也会修剪掉普通的尾部，代价是每30个请求大约多出2个。可靠性工程很少让好的情况变得更快。它让坏的情况保持接近好的情况，而这正是用户真正会注意到的。",
    # ------------------------------------------------------------------ s16_frontier
    "Chapter fifteen, the frontier. Can we predict the failures":
        "第十五章：前沿。我们能预测那些持续存在的故障吗？",
    "The easy failures are the ones where something stops.":
        "容易的故障，是那些有某样东西停下来的故障。<bookmark mark='a'/>困难的故障是灰色的：一个副本的健康检查回答 OK，因为这个检查又便宜又快，<bookmark mark='b'/>"
        "而用户的真实请求却因为一块慢磁盘、一条丢包的链路或一个卡住的线程而超时。<bookmark mark='c'/>Peng Huang 和同事在2017年给它起了名字，"
        "并把它的原因称为差异可观测性：故障检测器和应用程序看到的是不同的世界。<bookmark mark='d'/>补救办法是像用户那样判断健康状况，根据真实请求的结果，"
        "正如那项任务最好的客户端剔除那个慢副本时所做的那样。",
    'f"Metastable failures are the frontier':
        "亚稳态故障是前沿上最尖锐的问题。Nathan Bronson 和同事在2021年描述了它们，而 Lexiang Huang 和同事在第二年，在许多公司的生产系统中发现了它们。"
        "<bookmark mark='a'/>这是我们第三章那台会重试的服务器，受到不同大小的触发因素的冲击：它的容量降到正常值的某个比例，持续若干秒。<bookmark mark='b'/>"
        "在这{len(rows)}种情况中，有{n_stuck}种在触发因素消失一分钟之后，系统仍然处于崩溃状态，被它自己的重试困在那里。<bookmark mark='c'/>"
        "绿色和红色之间的边界，是运维人员最需要知道的东西，而今天它要靠实验，或者靠一次中断才能找到。还没有一般性的理论能根据一个系统的设计来预测它。",
    "Three lines of research. <bookmark mark='a'/> Models of":
        "三条研究方向。<bookmark mark='a'/>亚稳态的模型：用排队模型和模拟器找出恢复与崩溃之间的边界，这样就能事先针对它来设计，而不是事后才发现它。<bookmark mark='b'/>"
        "更安全的变更：既然大多数中断都发生在一次变更之后，那就有渐进式交付、自动回滚，以及像检查代码那样检查配置。<bookmark mark='c'/>还有值班的机器："
        "阅读告警、日志和过去的事故，并提出根本原因的语言模型。Microsoft 和其他公司已经发表了对这类系统的研究；它们的建议仍然由人来判断。<bookmark mark='d'/>"
        "这三条方向之下，有一个共同的开放问题：如何对一个运行中的系统整体陈述并检验保证。",
    "Open problems. <bookmark mark='a'/> Predicting from a design":
        "未解决的问题。<bookmark mark='a'/>根据一个设计，预测它能扛过哪些触发因素。<bookmark mark='b'/>根据用户自己的请求，快速地检测灰色故障，"
        "并且误报很少。<bookmark mark='c'/>对于给定的风险偏好，决定一项变更应该推出得多慢。<bookmark mark='d'/>还有根据遥测数据找出根本原因："
        "哪些信号就够了，以及一个模型的答案能被信任到什么程度。<bookmark mark='e'/>这一部分的研究题要求的，正是我们刚刚画出的那张图，只不过要推导出来，"
        "而不是模拟出来：对于一台给定容量、负载、超时和重试策略的服务器，找出在其之后它再也无法恢复的那些触发因素的精确集合，并给出证明。",
    # ------------------------------------------------------------------ s17_outro
    "What we built in this part. Availability that multiplies in":
        "这一部分我们构建了什么。可用性：串联时相乘，并联时得到挽救，直到一个共同原因打破了它所依赖的独立性。一份错误预算，以及由它推导出的告警，对真正的麻烦迅速呼叫，对小波动保持安静。"
        "重试：它能在触发因素消失很久之后，仍把一个系统困在崩溃中，还有防止这种情况的退避、抖动和预算。断路器、舱壁、负载削减、剔除和对冲。不会说谎的指标、草图、追踪和剖析数据，"
        "以及会说谎的负载生成器。还有那项任务自己的服务，被故意破坏，却保持在它的目标之内。一个思想贯穿其中：可靠性不是靠期望得来的，而是被测量出来、用代价换来的。",
    "Where this comes back. Part 51 renders frames against a":
        "这些内容会在哪里再出现。第51部分在16毫秒的预算内渲染每一帧，这是它自己的一个目标。第54部分在协议和配置上线之前证明它们是正确的。第55部分追问我们部署的软件到底能不能被信任。"
        "第59部分回到分布式算法的理论，以及它们做不到什么。而第60部分为单一的一种工作专门构建硬件，在那里每一瓦都有预算。",
    "In practice. Define objectives in the terms your users feel,":
        "实践中。用用户能感受到的语言来定义目标，并定一份整个团队都同意花费的错误预算。根据预算消耗得多快来告警，用一个长窗口和一个短窗口，而不是对每一个症状都告警。重试时要带上超时、"
        "抖动和预算，而且绝不在每一层同时重试。用直方图或草图来测量延迟，从一个请求本应被发送的时刻算起。还要从失败中学习：不追责的事后复盘，以及从很小的爆炸半径开始的混沌实验。",
    "Six problems, with full solutions in the part's notes. Pause":
        "六道习题，完整解答在这一部分的笔记里。可以在任何一道上暂停。第五道是构建题：给一个客户端加上断路器和重试预算，并测量在一次容量下降期间它们起了什么作用。最后一道标有星号，"
        "是研究题：推导出，而不是模拟出，那些会让一台会重试的服务器无法恢复的触发因素。",
    "Next time, Part 51, which opens Act Ten, Horizons and Trust:":
        "下一次，第51部分，它将开启第十幕“视野与信任”：光与像素。一幅图像是数以百万计的光的样本。把三角形投影到屏幕上，是线性代数再加一次除法；把样本取对，又是 Nyquist；"
        "而光的物理是一个积分方程，我们自己的路径追踪器一次追踪一条反弹的光线来求解它。",
    "The books and papers this part follows are on screen and in":
        "这一部分所依据的书和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {"one": "一", "two": "两", "three": "三", "four": "四", "five": "五", "six": "六", "seven": "七",
           "eight": "八", "nine": "九", "ten": "十"}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
