"""Chinese narration for cs48: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第48部分：系统设计（一）：基本构件"

CHAPTERS = {
    "Hook": "餐巾纸",
    "Method": "1. 设计是怎样做出来的",
    "Balancing": "2. 负载均衡",
    "Caching": "3. 缓存：放在哪里，保留什么",
    "Invalidation": "4. 缓存：过时与击穿",
    "Limits": "5. 限流",
    "Async": "6. 队列与异步",
    "Storage": "7. 选择存储",
    "Sharding": "8. 分片",
    "Replication": "9. 实践中的复制",
    "Ids": "10. 唯一 ID",
    "Blobs": "11. 大对象与边缘",
    "Geo": "12. 把地图变成键",
    "Realtime": "13. 实时构件",
    "Job": "14. 作为服务的那项任务",
    "Frontier": "15. 前沿：作为一门科学的设计",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Look up zebra in a dictionary. You don't open it in the middle. You open it near the end, because you know how words are spread.":
        "在词典里查 zebra。你不会从中间翻开。你会翻到快结尾的地方，因为你知道单词大致怎么分布。<bookmark mark='a'/>要查 aardvark，你几乎不用往里翻。<bookmark mark='b'/>普通的索引可不知道这些。它总是在问：大了还是小了，大了还是小了。<bookmark mark='c'/>一种数据结构，能学会你对词典的这点了解吗？",
    # ------------------------------------------------------------------ the opening
    "Before a new bridge opens, engineers often park a row of loaded lorries on it, and measure how far it sags.":
        "新桥通车之前，工程师常常会让一排满载的卡车停在上面，量一量桥面下沉多少。<bookmark mark='a'/>图纸说它撑得住。他们还是要挑一个安静的早晨查一查。<bookmark mark='b'/>我们有一份纸上的设计，还有一张餐巾纸说它撑得住。<bookmark mark='c'/>该把卡车开上去了。",
    # ------------------------------------------------------------------ the opening
    "Are we there yet? <bookmark mark='a'/> Ten minutes later: are we there yet? Most of the answers are no. <bookmark mark='b'/> And if you do arrive just after the question, nobody in the back knows for ten minutes. <bookmark mark='c'/> It would be so much easier if the driver simply spoke up. But on the web, servers were made to answer, never to speak first.":
        "到了没有？<bookmark mark='a'/>十分钟后：到了没有？大多数时候答案都是没有。<bookmark mark='b'/>要是刚问完就到了，后座上的人还得过十分钟才知道。<bookmark mark='c'/>如果司机到了就说一声，那该多省事。可在网络上，服务器生来只会回答，从不先开口。",
    # ------------------------------------------------------------------ the opening
    "Put every house in the country in one long line, so that neighbours on the map are neighbours in the line.":
        "把全国的房子排成长长的一列，让地图上的邻居在队伍里也挨着。<bookmark mark='a'/>从西往东排，下一家可能在很远的北边。<bookmark mark='b'/>一个镇一个镇地排，镇边上总有人和马路对面的人家被隔开。<bookmark mark='c'/>普通的索引恰恰就是这样一列。它能做到多好？",
    # ------------------------------------------------------------------ the opening
    "An art museum keeps a card for every painting: its name, its painter, and its shelf.":
        "美术馆给每幅画留一张卡片：画名、画家、放在哪个架子上。<bookmark mark='a'/>没人会把画粘在卡片上。<bookmark mark='b'/>有学者想看画，管理员也不会把它搬到人家家里去。<bookmark mark='c'/>管理员开一张通行证：这扇门，这个架子，到五点为止。大东西待着不动，小东西指向它。",
    # ------------------------------------------------------------------ the opening
    "Two people sell raffle tickets at the two doors of a hall, each from a roll that starts at one.":
        "两个人在卖抽奖券，大厅两个门口各一个。每人手里一卷，都从一号开始。<bookmark mark='a'/>到了晚上开奖，四十七号中奖，两个人站了起来。<bookmark mark='b'/>他们可以共用一卷，在两个门之间不停地跑。<bookmark mark='c'/>或者一个卖单号，另一个卖双号。怎样才能互不询问，又发得出不重复的名字？",
    # ------------------------------------------------------------------ the opening
    "In a theatre, an understudy learns every line of the leading part, and waits in the wings.":
        "在剧院里，替补演员背熟了主角的每一句台词，在侧幕等着。<bookmark mark='a'/>有天晚上，主角没来。等了十分钟，替补走上台，戏开演了。<bookmark mark='b'/>这时另一边的门开了，主角走了进来，原来只是堵在路上。<bookmark mark='c'/>一个舞台，两个主角。准备一份备用的，其实是容易的部分。",
    # ------------------------------------------------------------------ the opening
    "A school gives out timetables from three tables: A to H, I to Q, R to Z.":
        "学校在三张桌子上发课表。A到H，I到Q，R到Z。<bookmark mark='a'/>今年姓 Smith 的特别多，其中一队排到了门外。<bookmark mark='b'/>于是第二年改按学号的最后一位来分。每一队都一样长。<bookmark mark='c'/>可这下两姐妹排在了不同的队里，妈妈两边都得去。到底该按什么来分？",
    # ------------------------------------------------------------------ the opening
    "A family photo album is in order of date. Ask for last summer, and you have it in seconds.":
        "家里的相册按日期排。要看去年夏天的，几秒钟就能找到。<bookmark mark='a'/>要看奶奶的每一张照片，就得把整本翻一遍。<bookmark mark='b'/>你可以另做一本，每人一页。这样找奶奶很快，可每张新照片都要贴两次。<bookmark mark='c'/>没有哪本相册是最好的。要看大家会来找什么。",
    # ------------------------------------------------------------------ the opening
    "You take a coat to the cleaner's.":
        "你把大衣送去干洗店。<bookmark mark='a'/>你拿一张取衣单就回家，大衣挂在杆子上，等着轮到它。<bookmark mark='b'/>忙碌的周六，杆子上越挂越长；到了周日，又变短。<bookmark mark='c'/>但如果整个星期送来的都比洗好的多，多长的杆子也不够。那么，多忙才算太忙？",
    # ------------------------------------------------------------------ the opening
    "You get two pounds pocket money a week, and your money box holds ten. Anything over stays with your parents.":
        "你每周有两英镑零花钱，存钱罐最多装十英镑。超出的部分留在爸妈那里。<bookmark mark='a'/>所以你可以攒着，在游乐会上一个下午把十英镑花光。<bookmark mark='b'/>之后又是每周两英镑。<bookmark mark='c'/>所以爸妈知道你最多能花他们多少钱。繁忙的网站也希望对每个访客做到这一点。",
    # ------------------------------------------------------------------ the opening
    "You take a photo of the bus timetable, to save walking to the stop.":
        "你把公交时刻表拍了下来，这样就不用走到站台去看了。<bookmark mark='a'/>九月份，时刻表改了。照片没有改。<bookmark mark='b'/>你可以每周一重拍一张，这样最多错一个星期。<bookmark mark='c'/>可要是全村的人都在周一早上八点这么做，站台上就挤满了人。",
    # ------------------------------------------------------------------ the opening
    "The salt lives next to the cooker. The fondue set lives in the attic.":
        "盐放在灶台边上。火锅收在阁楼里。<bookmark mark='a'/>台面很小，放在上面的东西随手就能拿到。<bookmark mark='b'/>后来有人送你一台烤面包机，总得有样东西让位。是用得最少的？还是最久没碰过的？<bookmark mark='c'/>选错了，你就得爬上阁楼去拿盐。",
    # ------------------------------------------------------------------ the opening
    "You come to the tills with a full basket. There are twenty of them. Which queue?":
        "你提着满满一篮东西来到收银台。一共二十个。排哪一队？<bookmark mark='a'/>闭着眼睛选，可能正好排在一个买了一个月东西的人后面。<bookmark mark='b'/>把二十队全看一遍，找到最短的，等你走回去，已经有十个人排进去了。<bookmark mark='c'/>有个偷懒的办法，几乎和全看一遍一样好，而且只要看两眼。",
    # ------------------------------------------------------------------ the opening
    "Two friends decide to build a treehouse. One runs to fetch the saw.":
        "两个朋友决定搭一座树屋。一个跑去拿锯子。<bookmark mark='a'/>另一个站在树下，问些烦人的问题。有几个孩子？会一起上去吗？那根树枝有多结实？<bookmark mark='b'/>拿锯子的那位，午饭前就铺好了地板。它能站两个人，可要来五个。<bookmark mark='c'/>好问题比木板便宜。先问哪一个？",
    # ------------------------------------------------------------------ the opening
    "The token bucket is also a promise.":
        "令牌桶也是一个承诺。<bookmark mark='a'/>取任意一段时间，长度为s。开始时桶里最多有 sigma 个令牌。期间最多再滴进 rho 乘 s 个。每放行一个请求就花掉一个。<bookmark mark='b'/>所以不管调用者怎么做，放行的都不会超过 sigma 加 rho s。那是一条直线。<bookmark mark='c'/>我们检查了流量记录里十秒以内的每一段，没有一段越线。<bookmark mark='d'/>1991年，勒内·克鲁兹在这样的直线上建起了一套网络理论。它们可以相加，所以你知道一个服务最糟会面对什么。漏桶不一样。它把多余的请求排进队，匀速放出来，而令牌桶直接拒绝。",
    # ------------------------------------------------------------------ the opening
    "A design is a sequence of decisions, in order.":
        "设计是一连串有先后的决定。<bookmark mark='a'/>先是需求：必须做什么，做得多好。然后是容量模型，也就是要多大，再是数据和接口。<bookmark mark='b'/>之后才是方框和箭头，细看风险最大的部分，权衡，以及一份书面文档。<bookmark mark='c'/>有时细看会推翻一个估算，你就得回头。我们会带着一个小服务走一遍：文本分享。你存一段文字，得到一个链接。",
    # ------------------------------------------------------------------ the opening
    "Open connections have to be remembered.":
        "打开的连接是要记住的。<bookmark mark='a'/>每台连接服务器握着成千上万个。要联系一位用户，先查他们在哪台服务器上，再把消息发过去。<bookmark mark='b'/>一台服务器死了，它所有的客户端会同时涌向其他服务器。<bookmark mark='c'/>我们量过：一个服务停了十秒，客户端每秒重试一次。它们每秒发来990个请求，而它只能承受一百，直到第119秒才恢复。如果客户端每次多等一会儿，并加上随机量，峰值是381，第69秒就恢复了。<bookmark mark='d'/>所以客户端在随机的时刻回来，服务器停机之前先把自己清空。",
    # ------------------------------------------------------------------ the opening
    "When the leader dies, a follower must take over. First somebody has to notice.":
        "领导者死了，就要有一个跟随者接班。首先得有人发现。<bookmark mark='a'/>跟随者听着心跳，这里是每一百毫秒一次，太久没动静就开始怀疑。在我们抖动的网络上，等150毫秒大约十分之一秒就能发现崩溃，但每小时有250次误报。300毫秒，大约三次。三秒，一次也没有。<bookmark mark='b'/>然后最新的那个跟随者接班，客户端被引到它那里。<bookmark mark='c'/>旧领导者已经接受、却还没传出去的东西，就这么没了。<bookmark mark='d'/>除非每次写入都等一个跟随者确认。代价是每次写入多一个往返。",
    # ------------------------------------------------------------------ the opening
    "Look up zebra in a dictionary. You don't open it in the middle. You open it near the end, because you know how words are spread.":
        "在词典里查 zebra。你不会从中间翻开。你会翻到快结尾的地方，因为你知道单词大致怎么分布。<bookmark mark='a'/>要查 aardvark，你几乎不用往里翻。<bookmark mark='b'/>普通的索引可不知道这些。它总是在问：大了还是小了，大了还是小了。<bookmark mark='c'/>一种数据结构，能学会你对词典的这点了解吗？",
    # ------------------------------------------------------------------ the opening
    "Before a new bridge opens, engineers often park a row of loaded lorries on it, and measure how far it sags.":
        "新桥通车之前，工程师常常会让一排满载的卡车停在上面，量一量桥面下沉多少。<bookmark mark='a'/>图纸说它撑得住。他们还是要挑一个安静的早晨查一查。<bookmark mark='b'/>我们有一份纸上的设计，还有一张餐巾纸说它撑得住。<bookmark mark='c'/>该把卡车开上去了。",
    # ------------------------------------------------------------------ the opening
    "Are we there yet? <bookmark mark='a'/> Ten minutes later: are we there yet? Most of the answers are no. <bookmark mark='b'/> And if you do arrive just after the question, nobody in the back knows for ten minutes. <bookmark mark='c'/> It would be so much easier if the driver simply spoke up. But on the web, servers were made to answer, never to speak first.":
        "到了没有？<bookmark mark='a'/>十分钟后：到了没有？大多数时候答案都是没有。<bookmark mark='b'/>要是刚问完就到了，后座上的人还得过十分钟才知道。<bookmark mark='c'/>如果司机到了就说一声，那该多省事。可在网络上，服务器生来只会回答，从不先开口。",
    # ------------------------------------------------------------------ the opening
    "Put every house in the country in one long line, so that neighbours on the map are neighbours in the line.":
        "把全国的房子排成长长的一列，让地图上的邻居在队伍里也挨着。<bookmark mark='a'/>从西往东排，下一家可能在北边五百公里外。<bookmark mark='b'/>一个镇一个镇地排，镇边上总有人和马路对面的人家被隔开。<bookmark mark='c'/>普通的索引恰恰就是这样一列。它能做到多好？",
    # ------------------------------------------------------------------ the opening
    "An art museum keeps a card for every painting: its name, its painter, and its shelf.":
        "美术馆给每幅画留一张卡片：画名、画家、放在哪个架子上。<bookmark mark='a'/>没人会把画粘在卡片上。<bookmark mark='b'/>有学者想看画，管理员也不会把它搬到人家家里去。<bookmark mark='c'/>管理员开一张通行证：这扇门，这个架子，到五点为止。大东西待着不动，小东西指向它。",
    # ------------------------------------------------------------------ the opening
    "Two people sell raffle tickets at the two doors of a hall, each from a roll that starts at one.":
        "两个人在卖抽奖券，大厅两个门口各一个。每人手里一卷，都从一号开始。<bookmark mark='a'/>到了晚上开奖，四十七号中奖，两个人站了起来。<bookmark mark='b'/>他们可以共用一卷，在两个门之间不停地跑。<bookmark mark='c'/>或者一个卖单号，另一个卖双号。怎样才能互不询问，又发得出不重复的名字？",
    # ------------------------------------------------------------------ the opening
    "In a theatre, an understudy learns every line of the leading part, and waits in the wings.":
        "在剧院里，替补演员背熟了主角的每一句台词，在侧幕等着。<bookmark mark='a'/>有天晚上，主角没来。等了十分钟，替补走上台，戏开演了。<bookmark mark='b'/>这时另一边的门开了，主角走了进来，原来只是堵在路上。<bookmark mark='c'/>一个舞台，两个主角。准备一份备用的，其实是容易的部分。",
    # ------------------------------------------------------------------ the opening
    "A school gives out timetables from three tables: A to H, I to Q, R to Z.":
        "学校在三张桌子上发课表。A到H，I到Q，R到Z。<bookmark mark='a'/>今年姓 Smith 的特别多，其中一队排到了门外。<bookmark mark='b'/>于是第二年改按学号的最后一位来分。每一队都一样长。<bookmark mark='c'/>可这下两姐妹排在了不同的队里，妈妈两边都得去。到底该按什么来分？",
    # ------------------------------------------------------------------ the opening
    "A family photo album is in order of date. Ask for last summer, and you have it in seconds.":
        "家里的相册按日期排。要看去年夏天的，几秒钟就能找到。<bookmark mark='a'/>要看奶奶的每一张照片，就得把整本翻一遍。<bookmark mark='b'/>你可以另做一本，每人一页。这样找奶奶很快，可每张新照片都要贴两次。<bookmark mark='c'/>没有哪本相册是最好的。要看大家会来找什么。",
    # ------------------------------------------------------------------ the opening
    "You take a coat to the cleaner's.":
        "你把大衣送去干洗店。<bookmark mark='a'/>你不用站着等。拿一张取衣单就回家，大衣挂在杆子上，等着轮到它。<bookmark mark='b'/>忙碌的周六，杆子上越挂越长；到了周日，又变短。<bookmark mark='c'/>但如果整个星期送来的都比洗好的多，多长的杆子也不够。那么，多忙才算太忙？",
    # ------------------------------------------------------------------ the opening
    "You get two pounds pocket money a week, and your money box holds ten. Anything over stays with your parents.":
        "你每周有两英镑零花钱，存钱罐最多装十英镑。超出的部分留在爸妈那里。<bookmark mark='a'/>所以你可以攒着，在游乐会上一个下午把十英镑花光。<bookmark mark='b'/>之后又是每周两英镑。<bookmark mark='c'/>所以爸妈知道你最多能花他们多少钱。繁忙的网站也希望对每个访客做到这一点。",
    # ------------------------------------------------------------------ the opening
    "You take a photo of the bus timetable, so you don't have to walk to the stop to read it.":
        "你把公交时刻表拍了下来，这样就不用走到站台去看了。<bookmark mark='a'/>九月份，时刻表改了。照片没有改。<bookmark mark='b'/>你可以每周一重拍一张，这样最多错一个星期。<bookmark mark='c'/>可要是全村的人都在周一早上八点这么做，站台上就挤满了人。",
    # ------------------------------------------------------------------ the opening
    "The salt lives next to the cooker. The fondue set lives in the attic.":
        "盐放在灶台边上。火锅收在阁楼里。<bookmark mark='a'/>台面很小，放在上面的东西随手就能拿到。<bookmark mark='b'/>后来有人送你一台烤面包机，总得有样东西让位。是用得最少的？还是最久没碰过的？<bookmark mark='c'/>选错了，你就得爬上阁楼去拿盐。",
    # ------------------------------------------------------------------ the opening
    "You come to the tills with a full basket. There are twenty of them. Which queue?":
        "你提着满满一篮东西来到收银台。一共二十个。排哪一队？<bookmark mark='a'/>闭着眼睛选，可能正好排在一个买了一个月东西的人后面。<bookmark mark='b'/>把二十队全看一遍，找到最短的，等你走回去，已经有十个人排进去了。<bookmark mark='c'/>有个偷懒的办法，几乎和全看一遍一样好，而且只要看两眼。",
    # ------------------------------------------------------------------ the opening
    "Two friends decide to build a treehouse. One runs to fetch the saw.":
        "两个朋友决定搭一座树屋。一个跑去拿锯子。<bookmark mark='a'/>另一个站在树下，问些烦人的问题。有几个孩子？会一起上去吗？那根树枝有多结实？<bookmark mark='b'/>拿锯子的那位，午饭前就铺好了地板。它能站两个人，可要来五个。<bookmark mark='c'/>好问题比木板便宜。先问哪一个？",
    # ------------------------------------------------------------------ the opening
    "Some questions span shards anyway.":
        "有些问题还是会跨分片。<bookmark mark='a'/>选好键，让常见的问题不跨。按客户分片，把每个客户的用户、订单和发票放在同一台机器上。<bookmark mark='b'/>要同时改两个分片，就需要两阶段提交。每个分片投票同意，并锁住自己的行。<bookmark mark='c'/>在我们的模拟里，协调者刚决定提交就崩溃了，所有参与者把锁握了三十一秒，直到它回来。<bookmark mark='d'/>所以按每次操作只碰一个分片来设计，另一条路留给少数情况。",
    # ------------------------------------------------------------------ the opening
    "Data grows, and then shards must split or move.":
        "数据在增长，分片就得拆分或搬家。<bookmark mark='a'/>用机器数去取余，就是我们之前见过的陷阱。从十台变成十一台，搬动了百分之九十一的键，而其实十一分之一就够了。环只搬了不到百分之九。<bookmark mark='b'/>很多系统一开始就建远多于机器数的分区，整个整个地搬。新机器从别人那里各拿几个，键从不换分区。<bookmark mark='c'/>搬家本身是一支小心的舞。复制分区，把期间到来的写入转过去，切换路由表，最后才删掉旧的。",
    # ------------------------------------------------------------------ the opening
    "Some work needn't happen while the caller waits, like resizing an image or sending an email.":
        "有些活儿不必让调用者干等，比如缩放图片、发送邮件。<bookmark mark='a'/>网页服务器把请求记下，往队列里放一个任务，立刻回答：已接受。工人按自己的节奏取任务。<bookmark mark='b'/>突发的流量现在只是把队列填满，然后慢慢排空。速度的问题变成了等待的问题。<bookmark mark='c'/>但前提是工人平均跟得上。队列能吸收突发，却补不了长期的不足。<bookmark mark='d'/>换来的是，调用者不必等慢活，失败的任务可以重来，两边也可以各自扩大。",
    # ------------------------------------------------------------------ the opening
    "The token bucket is also a promise.":
        "令牌桶也是一个承诺。<bookmark mark='a'/>取任意一段时间，长度为s。开始时桶里最多有 sigma 个令牌。期间最多再滴进 rho 乘 s 个。每放行一个请求就花掉一个。<bookmark mark='b'/>所以不管调用者怎么做，放行的都不会超过 sigma 加 rho s。那是一条直线。<bookmark mark='c'/>我们检查了流量记录里十秒以内的每一段，没有一段越线。<bookmark mark='d'/>1991年，勒内·克鲁兹在这样的直线上建起了一套网络理论。它们可以相加，所以你知道一个服务最糟会面对什么。漏桶不一样。它把多余的请求排进队，匀速放出来，而令牌桶直接拒绝。",
    # ------------------------------------------------------------------ the opening
    "How many workers? Little's law says that the number of jobs being worked on is how fast they come, times how long each takes.":
        "要多少工人？利特尔定律说，正在处理的任务数等于到达的速度乘以每个任务的时长。<bookmark mark='a'/>我们的餐巾纸上是每秒210次写入。如果每次引出一个半秒的任务，平均就有105个工人在忙。<bookmark mark='b'/>让他们七成忙，就需要150个。一个队列供许多工人，可以比许多小队列跑得更满。<bookmark mark='c'/>当最老的任务等得太久时就加工人，而不是看处理器忙不忙。还要给队列设上限，好早点拒绝过载。<bookmark mark='d'/>下一部影片会用这种办法给整个系统定大小。",
    # ------------------------------------------------------------------ the opening
    "Open connections have to be remembered.":
        "打开的连接是要记住的。<bookmark mark='a'/>每台连接服务器握着成千上万个。要联系一位用户，先查他们在哪台服务器上，再把消息发过去。<bookmark mark='b'/>一台服务器死了，它所有的客户端会同时涌向其他服务器。<bookmark mark='c'/>我们量过：一个服务停了十秒，客户端每秒重试一次。它们每秒发来990个请求，而它只能承受一百，直到第119秒才恢复。如果客户端每次多等一会儿，并加上随机量，峰值是381，第69秒就恢复了。<bookmark mark='d'/>所以客户端在随机的时刻回来，服务器停机之前先把自己清空。",
    # ------------------------------------------------------------------ the opening
    "Random IDs scatter, and often we want them to sort by time.":
        "随机的编号四处散落，而我们常常希望它们按时间排序。<bookmark mark='a'/>推特2010年的 Snowflake 把一个名字装进64位。41位数着从某个起点开始的毫秒，10位标明机器，12位在同一毫秒内计数。<bookmark mark='b'/>这是七号机器发的三个。两个落在同一毫秒，所以计数器加一。第三个落在下一毫秒，于是时间走一格，计数器又从零开始。<bookmark mark='c'/>41位大约够用七十年，每台机器每毫秒能发4096个编号。<bookmark mark='d'/>2024年标准化的 UUID 第七版用128位做差不多的事：48位时间，再加74位随机数，所以完全不需要机器编号。",
    # ------------------------------------------------------------------ the opening
    "Look up zebra in a dictionary. You don't open it in the middle. You open it near the end, because you know how words are spread.":
        "在词典里查 zebra。你不会从中间翻开。你会翻到快结尾的地方，因为你知道单词大致怎么分布。<bookmark mark='a'/>要查 aardvark，你几乎不用往里翻。<bookmark mark='b'/>普通的索引可不知道这些。它总是在问：大了还是小了，大了还是小了。<bookmark mark='c'/>一种数据结构，能学会你对词典的这点了解吗？",
    # ------------------------------------------------------------------ the opening
    "Before a new bridge opens, engineers often park a row of loaded lorries on it, and measure how far it sags.":
        "新桥通车之前，工程师常常会让一排满载的卡车停在上面，量一量桥面下沉多少。<bookmark mark='a'/>图纸说它撑得住。他们还是要挑一个安静的早晨查一查。<bookmark mark='b'/>我们有一份纸上的设计，还有一张餐巾纸说它撑得住。<bookmark mark='c'/>该把卡车开上去了。",
    # ------------------------------------------------------------------ the opening
    "Are we there yet? <bookmark mark='a'/> Ten minutes later: are we there yet? Most of the answers are no. <bookmark mark='b'/> And if you do arrive just after the question, nobody in the back knows for ten minutes. <bookmark mark='c'/> It would be so much easier if the driver simply spoke up. But on the web, servers were made to answer, never to speak first.":
        "到了没有？<bookmark mark='a'/>十分钟后：到了没有？大多数时候答案都是没有。<bookmark mark='b'/>要是刚问完就到了，后座上的人还得过十分钟才知道。<bookmark mark='c'/>如果司机到了就说一声，那该多省事。可在网络上，服务器生来只会回答，从不先开口。",
    # ------------------------------------------------------------------ the opening
    "Put every house in the country in one long line, so that neighbours on the map are neighbours in the line.":
        "把全国的房子排成长长的一列，让地图上的邻居在队伍里也挨着。<bookmark mark='a'/>从西往东排，下一家可能在北边五百公里外。<bookmark mark='b'/>一个镇一个镇地排，镇边上总有人和马路对面的人家被隔开。<bookmark mark='c'/>普通的索引恰恰就是这样一列。它能做到多好？",
    # ------------------------------------------------------------------ the opening
    "An art museum keeps a card for every painting: its name, its painter, and its shelf.":
        "美术馆给每幅画留一张卡片：画名、画家、放在哪个架子上。<bookmark mark='a'/>没人会把画粘在卡片上。<bookmark mark='b'/>有学者想看画，管理员也不会把它搬到人家家里去。<bookmark mark='c'/>管理员开一张通行证：这扇门，这个架子，到五点为止。大东西待着不动，小东西指向它。",
    # ------------------------------------------------------------------ the opening
    "Two people sell raffle tickets at the two doors of a hall, each from a roll that starts at one.":
        "两个人在卖抽奖券，大厅两个门口各一个。每人手里一卷，都从一号开始。<bookmark mark='a'/>到了晚上开奖，四十七号中奖，两个人站了起来。<bookmark mark='b'/>他们可以共用一卷，在两个门之间不停地跑。<bookmark mark='c'/>或者一个卖单号，另一个卖双号。怎样才能互不询问，又发得出不重复的名字？",
    # ------------------------------------------------------------------ the opening
    "In a theatre, an understudy learns every line of the leading part, and waits in the wings.":
        "在剧院里，替补演员背熟了主角的每一句台词，在侧幕等着。<bookmark mark='a'/>有天晚上，主角没来。等了十分钟，替补走上台，戏开演了。<bookmark mark='b'/>这时另一边的门开了，主角走了进来，原来只是堵在路上。<bookmark mark='c'/>一个舞台，两个主角。准备一份备用的，其实是容易的部分。",
    # ------------------------------------------------------------------ the opening
    "A school gives out timetables from three tables: A to H, I to Q, R to Z.":
        "学校在三张桌子上发课表。A到H，I到Q，R到Z。<bookmark mark='a'/>今年姓 Smith 的特别多，其中一队排到了门外。<bookmark mark='b'/>于是第二年改按学号的最后一位来分。每一队都一样长。<bookmark mark='c'/>可这下两姐妹排在了不同的队里，妈妈两边都得去。到底该按什么来分？",
    # ------------------------------------------------------------------ the opening
    "A family photo album is in order of date. Ask for last summer, and you have it in seconds.":
        "家里的相册按日期排。要看去年夏天的，几秒钟就能找到。<bookmark mark='a'/>要看奶奶的每一张照片，就得把整本翻一遍。<bookmark mark='b'/>你可以另做一本，每人一页。这样找奶奶很快，可每张新照片都要贴两次。<bookmark mark='c'/>没有哪本相册是最好的。要看大家会来找什么。",
    # ------------------------------------------------------------------ the opening
    "You take a coat to the cleaner's.":
        "你把大衣送去干洗店。<bookmark mark='a'/>你不用站着等。拿一张取衣单就回家，大衣挂在杆子上，等着轮到它。<bookmark mark='b'/>忙碌的周六，杆子上越挂越长；到了周日，又变短。<bookmark mark='c'/>但如果整个星期送来的都比洗好的多，多长的杆子也不够。那么，多忙才算太忙？",
    # ------------------------------------------------------------------ the opening
    "You get two pounds pocket money a week, and your money box holds ten. Anything over stays with your parents.":
        "你每周有两英镑零花钱，存钱罐最多装十英镑。超出的部分留在爸妈那里。<bookmark mark='a'/>所以你可以攒着，在游乐会上一个下午把十英镑花光。<bookmark mark='b'/>之后又是每周两英镑。<bookmark mark='c'/>所以爸妈知道你最多能花他们多少钱。繁忙的网站也希望对每个访客做到这一点。",
    # ------------------------------------------------------------------ the opening
    "You take a photo of the bus timetable, so you don't have to walk to the stop to read it.":
        "你把公交时刻表拍了下来，这样就不用走到站台去看了。<bookmark mark='a'/>九月份，时刻表改了。照片没有改。<bookmark mark='b'/>你可以每周一重拍一张，这样最多错一个星期。<bookmark mark='c'/>可要是全村的人都在周一早上八点这么做，站台上就挤满了人。",
    # ------------------------------------------------------------------ the opening
    "The salt lives next to the cooker. The fondue set lives in the attic.":
        "盐放在灶台边上。火锅收在阁楼里。<bookmark mark='a'/>台面很小，放在上面的东西随手就能拿到。<bookmark mark='b'/>后来有人送你一台烤面包机，总得有样东西让位。是用得最少的？还是最久没碰过的？<bookmark mark='c'/>选错了，你就得爬上阁楼去拿盐。",
    # ------------------------------------------------------------------ the opening
    "You come to the tills with a full basket. There are twenty of them. Which queue?":
        "你提着满满一篮东西来到收银台。一共二十个。排哪一队？<bookmark mark='a'/>闭着眼睛选，可能正好排在一个买了一个月东西的人后面。<bookmark mark='b'/>把二十队全看一遍，找到最短的，等你走回去，已经有十个人排进去了。<bookmark mark='c'/>有个偷懒的办法，几乎和全看一遍一样好，而且只要看两眼。",
    # ------------------------------------------------------------------ the opening
    "Two friends decide to build a treehouse. One runs to fetch the saw.":
        "两个朋友决定搭一座树屋。一个跑去拿锯子。<bookmark mark='a'/>另一个站在树下，问些烦人的问题。有几个孩子？会一起上去吗？那根树枝有多结实？<bookmark mark='b'/>拿锯子的那位，午饭前就铺好了地板。它能站两个人，可要来五个。<bookmark mark='c'/>好问题比木板便宜。先问哪一个？",
    # ------------------------------------------------------------------ the opening
    "When the leader dies, a follower must take over. First somebody has to notice.":
        "领导者死了，就要有一个跟随者接班。首先得有人发现。<bookmark mark='a'/>跟随者听着心跳，这里是每一百毫秒一次，太久没动静就开始怀疑。在我们抖动的网络上，等150毫秒大约十分之一秒就能发现崩溃，但每小时有250次误报。300毫秒，大约三次。三秒，一次也没有。<bookmark mark='b'/>然后最新的那个跟随者接班，客户端被引到它那里。<bookmark mark='c'/>旧领导者已经接受、却还没传出去的东西，就这么没了。<bookmark mark='d'/>除非每次写入都等一个跟随者确认。代价是每次写入多一个往返。",
    # ------------------------------------------------------------------ the opening
    "When the cache is full, something must go.":
        "缓存满了，总得有东西出去。<bookmark mark='a'/>LRU 扔掉最久没用过的。它适应得快，但只要扫过一遍没人再要的东西，就被冲光了。<bookmark mark='b'/>LFU 扔掉用得最少的。它很难忘掉昨天的宠儿。<bookmark mark='c'/>W-TinyLFU 把两者结合起来。新来的先在一个小小的 LRU 窗口里等。只有当它用得比它要挤掉的那个更多，才能进主缓存。次数记在一个小草图里，时不时减半，好让它忘事。<bookmark mark='d'/>我们跑了一次冷键的一次性扫描，LRU 的热门条目马上就回来了。几乎所有损失都是扫描自己的未命中。",
    # ------------------------------------------------------------------ the opening
    "Requirements come in two kinds.":
        "需求有两种。<bookmark mark='a'/>有些说系统做什么：新建一段文本并拿到链接，读取它，让它过期。<bookmark mark='b'/>另一些说做得多好：快，可用，不丢东西。只是词的话，没法检查。<bookmark mark='c'/>所以把它们变成一段时间内的数字。99%的读取在200毫秒以内。30天内99.9%的请求成功。这些叫做服务等级目标。<bookmark mark='d'/>第二条给出错留了每月大约43分钟。这就是你的错误预算，你可以花掉它。",
    # ------------------------------------------------------------------ the opening
    "Look up zebra in a dictionary. You don't open it in the middle. You open it near the end, because you know how words are spread.":
        "在词典里查 zebra。你不会从中间翻开。你会翻到快结尾的地方，因为你知道单词大致怎么分布。<bookmark mark='a'/>要查 aardvark，你几乎不用往里翻。<bookmark mark='b'/>普通的索引可不知道这些。它总是在问：大了还是小了，大了还是小了。<bookmark mark='c'/>一种数据结构，能学会你对词典的这点了解吗？",
    # ------------------------------------------------------------------ the opening
    "Before a new bridge opens, engineers often park a row of loaded lorries on it, and measure how far it sags.":
        "新桥通车之前，工程师常常会让一排满载的卡车停在上面，量一量桥面下沉多少。<bookmark mark='a'/>图纸说它撑得住。他们还是要挑一个安静的早晨查一查。<bookmark mark='b'/>我们有一份纸上的设计，还有一张餐巾纸说它撑得住。<bookmark mark='c'/>该把卡车开上去了。",
    # ------------------------------------------------------------------ the opening
    "Are we there yet? <bookmark mark='a'/> Ten minutes later: are we there yet? Most of the answers are no. <bookmark mark='b'/> And if you do arrive just after the question, nobody in the back knows for ten minutes. <bookmark mark='c'/> It would be so much easier if the driver simply spoke up. But on the web, servers were made to answer, never to speak first.":
        "到了没有？<bookmark mark='a'/>十分钟后：到了没有？大多数时候答案都是没有。<bookmark mark='b'/>要是刚问完就到了，后座上的人还得过十分钟才知道。<bookmark mark='c'/>如果司机到了就说一声，那该多省事。可在网络上，服务器生来只会回答，从不先开口。",
    # ------------------------------------------------------------------ the opening
    "Put every house in the country in one long line, so that neighbours on the map are neighbours in the line.":
        "把全国的房子排成长长的一列，让地图上的邻居在队伍里也挨着。<bookmark mark='a'/>从西往东排，下一家可能在北边五百公里外。<bookmark mark='b'/>一个镇一个镇地排，镇边上总有人和马路对面的人家被隔开。<bookmark mark='c'/>普通的索引恰恰就是这样一列。它能做到多好？",
    # ------------------------------------------------------------------ the opening
    "An art museum keeps a card for every painting: its name, its painter, and its shelf.":
        "美术馆给每幅画留一张卡片：画名、画家、放在哪个架子上。<bookmark mark='a'/>没人会把画粘在卡片上。<bookmark mark='b'/>有学者想看画，管理员也不会把它搬到人家家里去。<bookmark mark='c'/>管理员开一张通行证：这扇门，这个架子，到五点为止。大东西待着不动，小东西指向它。",
    # ------------------------------------------------------------------ the opening
    "Two people sell raffle tickets at the two doors of a hall, each from a roll that starts at one.":
        "两个人在卖抽奖券，大厅两个门口各一个。每人手里一卷，都从一号开始。<bookmark mark='a'/>到了晚上开奖，四十七号中奖，两个人站了起来。<bookmark mark='b'/>他们可以共用一卷，在两个门之间不停地跑。<bookmark mark='c'/>或者一个卖单号，另一个卖双号。怎样才能互不询问，又发得出不重复的名字？",
    # ------------------------------------------------------------------ the opening
    "In a theatre, an understudy learns every line of the leading part, and waits in the wings.":
        "在剧院里，替补演员背熟了主角的每一句台词，在侧幕等着。<bookmark mark='a'/>有天晚上，主角没来。等了十分钟，替补走上台，戏开演了。<bookmark mark='b'/>这时另一边的门开了，主角走了进来，原来只是堵在路上。<bookmark mark='c'/>一个舞台，两个主角。准备一份备用的，其实是容易的部分。",
    # ------------------------------------------------------------------ the opening
    "A school gives out timetables from three tables: A to H, I to Q, R to Z.":
        "学校在三张桌子上发课表。A到H，I到Q，R到Z。<bookmark mark='a'/>今年姓 Smith 的特别多，其中一队排到了门外。<bookmark mark='b'/>于是第二年改按学号的最后一位来分。每一队都一样长。<bookmark mark='c'/>可这下两姐妹排在了不同的队里，妈妈两边都得去。到底该按什么来分？",
    # ------------------------------------------------------------------ the opening
    "A family photo album is in order of date. Ask for last summer, and you have it in seconds.":
        "家里的相册按日期排。要看去年夏天的，几秒钟就能找到。<bookmark mark='a'/>要看奶奶的每一张照片，就得把整本翻一遍。<bookmark mark='b'/>你可以另做一本，每人一页。这样找奶奶很快，可每张新照片都要贴两次。<bookmark mark='c'/>没有哪本相册是最好的。要看大家会来找什么。",
    # ------------------------------------------------------------------ the opening
    "You take a coat to the cleaner's.":
        "你把大衣送去干洗店。<bookmark mark='a'/>你不用站着等。拿一张取衣单就回家，大衣挂在杆子上，等着轮到它。<bookmark mark='b'/>忙碌的周六，杆子上越挂越长；到了周日，又变短。<bookmark mark='c'/>但如果整个星期送来的都比洗好的多，多长的杆子也不够。那么，多忙才算太忙？",
    # ------------------------------------------------------------------ the opening
    "You get two pounds pocket money a week, and your money box holds ten. Anything over stays with your parents.":
        "你每周有两英镑零花钱，存钱罐最多装十英镑。超出的部分留在爸妈那里。<bookmark mark='a'/>所以你可以攒着，在游乐会上一个下午把十英镑花光。<bookmark mark='b'/>之后又是每周两英镑。<bookmark mark='c'/>所以爸妈知道你最多能花他们多少钱。繁忙的网站也希望对每个访客做到这一点。",
    # ------------------------------------------------------------------ the opening
    "You take a photo of the bus timetable, so you don't have to walk to the stop to read it.":
        "你把公交时刻表拍了下来，这样就不用走到站台去看了。<bookmark mark='a'/>九月份，时刻表改了。照片没有改。<bookmark mark='b'/>你可以每周一重拍一张，这样最多错一个星期。<bookmark mark='c'/>可要是全村的人都在周一早上八点这么做，站台上就挤满了人。",
    # ------------------------------------------------------------------ the opening
    "The salt lives next to the cooker. The fondue set lives in the attic.":
        "盐放在灶台边上。火锅收在阁楼里。<bookmark mark='a'/>台面很小，放在上面的东西随手就能拿到。<bookmark mark='b'/>后来有人送你一台烤面包机，总得有样东西让位。是用得最少的？还是最久没碰过的？<bookmark mark='c'/>选错了，你就得爬上阁楼去拿盐。",
    # ------------------------------------------------------------------ the opening
    "You come to the tills with a full basket. There are twenty of them. Which queue?":
        "你提着满满一篮东西来到收银台。一共二十个。排哪一队？<bookmark mark='a'/>闭着眼睛选，可能正好排在一个买了一个月东西的人后面。<bookmark mark='b'/>把二十队全看一遍，找到最短的，等你走回去，已经有十个人排进去了。<bookmark mark='c'/>有个偷懒的办法，几乎和全看一遍一样好，而且只要看两眼。",
    # ------------------------------------------------------------------ the opening
    "Two friends decide to build a treehouse. One runs to fetch the saw.":
        "两个朋友决定搭一座树屋。一个跑去拿锯子。<bookmark mark='a'/>另一个站在树下，问些烦人的问题。有几个孩子？会一起上去吗？那根树枝有多结实？<bookmark mark='b'/>拿锯子的那位，午饭前就铺好了地板。它能站两个人，可要来五个。<bookmark mark='c'/>好问题比木板便宜。先问哪一个？",
    # ------------------------------------------------------------------ the opening
    "The green dot beside a name is a failure detector.":
        "名字旁边的绿点就是一个故障检测器。<bookmark mark='a'/>每次心跳都给一个会过期的键续期。心跳停了，绿点也就没了。<bookmark mark='b'/>这个取舍我们见过。心跳每十分之一秒一次，大约一百毫秒就能察觉的超时，每小时有几百次误报。一次也不误报的，要三秒。有一种叫 phi 累积的检测器会适应它见过的延迟。<bookmark mark='c'/>而且每次变化对每个好友都是新闻，所以很多应用只为屏幕上的人取绿点。",
    # ------------------------------------------------------------------ the opening
    "Notifications reach people who aren't looking.":
        "通知要送达没在看屏幕的人。<bookmark mark='a'/>事件进入一个服务，它检查用户想要什么，限制数量，给每条盖上一次性的键。一个队列给每个渠道的工人供活：推送、邮件、短信。<bookmark mark='b'/>推送走苹果或谷歌的服务，因为手机为所有应用只保持一条连接。<bookmark mark='c'/>各自轮询的应用会不停地唤醒无线电。在我们的模型里，相隔二十秒的十次请求大约花130焦耳。同样十次放在一起，只要16.5焦耳。<bookmark mark='d'/>消息可能到两次，有了那个键，手机就能丢掉重复的。",
    # ------------------------------------------------------------------ the opening
    "But clocks can't be trusted.":
        "但时钟不可信。<bookmark mark='a'/>假设一台机器的时钟被往回拨了五毫秒。<bookmark mark='b'/>生成器看到一个已经用过的毫秒，计数器从零开始，造出一个以前造过的编号。<bookmark mark='c'/>办法是记住用过的最后时间，绝不低于它。就在那里继续计数，数完了就等一等。<bookmark mark='d'/>不同机器的时钟也不一致，所以它们的编号只是大致有序。可以用来排序和翻页，但绝不要用它判断两次写入谁先谁后。",
    # ------------------------------------------------------------------ the opening
    "Even a perfect hash can't split a single key.":
        "再完美的哈希也拆不开单独一个键。<bookmark mark='a'/>取一百万个键，放在一百个分片上。如果都一样热门，最忙的分片是平均的1.04倍。<bookmark mark='b'/>但热门程度是偏斜的。齐夫指数为一时，光是第一名就占了百分之七的请求，它所在的分片接近平均的八倍。指数1.2时，将近二十倍。这就是名人问题：一个账号，几百万人关注。<bookmark mark='c'/>所以把热键本身拆开。给最热的十个键各加二十种后缀之一，读的时候再拼起来。<bookmark mark='d'/>指数为一时，最忙的分片就降到平均的两倍以下。",
    # ------------------------------------------------------------------ the opening
    "How many workers? Little's law says that the number of jobs being worked on is how fast they come, times how long each takes.":
        "要多少工人？利特尔定律说，正在处理的任务数等于到达的速度乘以每个任务的时长。<bookmark mark='a'/>我们的餐巾纸上是每秒210次写入。如果每次引出一个半秒的任务，平均就有105个工人在忙。<bookmark mark='b'/>让他们七成忙，就需要150个。一个队列供许多工人，可以比许多小队列跑得更满。<bookmark mark='c'/>当最老的任务等得太久时就加工人，而不是看处理器忙不忙。还要给队列设上限，好早点拒绝过载。<bookmark mark='d'/>下一部影片会用这种办法给整个系统定大小。",
    # ------------------------------------------------------------------ the opening
    "How long is the delay? <bookmark mark='a'/> When jobs come at random, and their sizes are random too, the mean time in the system is one over one minus how busy the workers are. At half load that's two service times. At ninety percent, ten. At ninety-five, about twenty-one. <bookmark mark='b'/> The slowest one percent are worse: forty-eight service times at ninety percent. <bookmark mark='c'/> Variety costs as much as load. At eighty percent, jobs all the same size wait three service times on average. With exponential sizes it's five, and with sizes that vary ten times as much, twenty-two. <bookmark mark='d'/> So leave room, and watch how long jobs wait, not only how busy the workers are.":
        "要等多久？<bookmark mark='a'/>任务随机到来、大小也随机时，在系统里的平均时间是一除以一减繁忙程度。半载时是两个服务时间。九成时是十个。九成五时大约二十一个。<bookmark mark='b'/>最慢的百分之一更糟：九成时要48个服务时间。<bookmark mark='c'/>大小不一和负载一样伤人。八成负载时，大小全都一样的任务平均等三个服务时间。指数分布的大小是五个，变化再大十倍的，是二十二个。<bookmark mark='d'/>所以要留余地，并且盯着任务等了多久，而不只是工人有多忙。",
    # ------------------------------------------------------------------ the opening
    "Sometimes the same key must reach the same server, because that's where its data is.":
        "有时同一个键必须到同一台服务器，因为它的数据就在那里。<bookmark mark='a'/>你可以用键的哈希除以服务器的数量取余数。可一旦有服务器离开，大多数键都要搬。<bookmark mark='b'/>一致性哈希把服务器和键放在一个环上。键归顺时针方向的下一台服务器，而每台服务器占着环上许多点，好让分布均匀。<bookmark mark='c'/>拿掉一台，只有它自己的键要搬，各自搬到下一台。",
    # ------------------------------------------------------------------ the opening
    "Only now, the boxes. <bookmark mark='a'/> Clients reach a load balancer, which spreads requests over identical application servers. They read through a cache, keep the records in a sharded key-value store, and put the texts in a blob store. <bookmark mark='b'/> Every box hides a question. Which server takes each request? Who hands out the identifiers? What happens when a popular entry expires, and a thousand requests miss at once? How is the data split? We'll take them one at a time.":
        "现在才轮到方框。<bookmark mark='a'/>客户端到达负载均衡器，它把请求分给一批相同的应用服务器。服务器先读缓存，把记录存进分片的键值存储，把正文放进对象存储。<bookmark mark='b'/>每个方框都藏着一个问题。哪台服务器接哪个请求？谁来发标识？热门条目过期、一千个请求同时落空时会怎样？数据怎么拆？我们一个一个来。",
    # ------------------------------------------------------------------ the opening
    "Then the data. <bookmark mark='a'/> A paste is a record: an identifier, an owner, when it was made, when it expires, its size, and where its text is kept. It's always looked up by its identifier, so a key-value store will do. <bookmark mark='b'/> Then the interface. When you create a paste you send a one-time key, so that if the request is sent twice, only one paste is made. <bookmark mark='c'/> Reading an expired paste says gone, not missing. <bookmark mark='d'/> And a list of pastes comes with a bookmark instead of a page number, so it stays right while it changes.":
        "然后是数据。<bookmark mark='a'/>一段文本是一条记录：标识，主人，何时创建，何时过期，大小，以及正文存在哪里。它总是按标识查找，所以键值存储就够了。<bookmark mark='b'/>然后是接口。新建时附上一个一次性的键，这样请求就算发了两遍，也只建一份。<bookmark mark='c'/>读取过期的文本，回答是已失效，而不是找不到。<bookmark mark='d'/>列出文本时给的是书签而不是页码，所以列表在变动中也不会错。",
    # ------------------------------------------------------------------ the opening
    "A design is a sequence of decisions, in order.":
        "设计是一连串有先后的决定。<bookmark mark='a'/>先是系统必须做什么，做得多好。然后是它要多大，数据，以及接口。<bookmark mark='b'/>之后才是方框和箭头，细看风险最大的部分，权衡，以及一份书面文档。<bookmark mark='c'/>有时细看会推翻一个估算，你就得回头。我们会带着一个小服务走一遍：文本分享。你存一段文字，得到一个链接。",
    # ------------------------------------------------------------------ the opening
    "Look up zebra in a dictionary. You don't open it in the middle. You open it near the end, because you know how words are spread.":
        "在词典里查 zebra。你不会从中间翻开。你会翻到快结尾的地方，因为你知道单词大致怎么分布。<bookmark mark='a'/>要查 aardvark，你几乎不用往里翻。<bookmark mark='b'/>普通的索引可不知道这些。它总是在问：大了还是小了，大了还是小了。<bookmark mark='c'/>一种数据结构，能学会你对词典的这点了解吗？",
    # ------------------------------------------------------------------ the opening
    "Before a new bridge opens, engineers often park a row of loaded lorries on it, and measure how far it sags.":
        "新桥通车之前，工程师常常会让一排满载的卡车停在上面，量一量桥面下沉多少。<bookmark mark='a'/>图纸说它撑得住。他们还是要挑一个安静的早晨查一查。<bookmark mark='b'/>我们有一份纸上的设计，还有一张餐巾纸说它撑得住。<bookmark mark='c'/>该把卡车开上去了。",
    # ------------------------------------------------------------------ the opening
    "Are we there yet? <bookmark mark='a'/> Ten minutes later: are we there yet? Most of the answers are no. <bookmark mark='b'/> And if you do arrive just after the question, nobody in the back knows for ten minutes. <bookmark mark='c'/> It would be so much easier if the driver simply spoke up. But on the web, servers were made to answer, never to speak first.":
        "到了没有？<bookmark mark='a'/>十分钟后：到了没有？大多数时候答案都是没有。<bookmark mark='b'/>要是刚问完就到了，后座上的人还得过十分钟才知道。<bookmark mark='c'/>如果司机到了就说一声，那该多省事。可在网络上，服务器生来只会回答，从不先开口。",
    # ------------------------------------------------------------------ the opening
    "Put every house in the country in one long line. The rule is that neighbours on the map should be neighbours in the line.":
        "把全国的房子排成长长的一列。规矩是：地图上的邻居，在队伍里也要挨着。<bookmark mark='a'/>从西往东排，队伍里的下一家可能在北边五百公里外。<bookmark mark='b'/>一个镇一个镇地排，会好一些，可在每个镇的边上，总有人和马路对面的人家被隔开。<bookmark mark='c'/>普通的索引恰恰就是这样一列。它能做到多好？",
    # ------------------------------------------------------------------ the opening
    "An art museum keeps a card for every painting: the name, the painter, and the shelf it's on. The cards fit in one drawer.":
        "美术馆给每幅画留一张卡片：画名、画家、放在哪个架子上。所有卡片装得进一个抽屉。<bookmark mark='a'/>没人会把画粘在卡片上。<bookmark mark='b'/>有学者想看画，管理员也不会把它搬到人家家里去。<bookmark mark='c'/>管理员开一张通行证：这扇门，这个架子，到五点为止。大东西待着不动，小东西指向它。",
    # ------------------------------------------------------------------ the opening
    "Two people are selling raffle tickets, one at each door of the hall. Each has a roll that starts at number one.":
        "两个人在卖抽奖券，大厅两个门口各一个。每人手里一卷，都从一号开始。<bookmark mark='a'/>到了晚上开奖，四十七号中奖，两个人站了起来。<bookmark mark='b'/>他们可以共用一卷，在两个门之间不停地跑。<bookmark mark='c'/>或者一个卖单号，另一个卖双号。怎样才能互不询问，又发得出不重复的名字？",
    # ------------------------------------------------------------------ the opening
    "In a theatre, an understudy learns every line of the leading part, and waits in the wings.":
        "在剧院里，替补演员背熟了主角的每一句台词，在侧幕等着。<bookmark mark='a'/>有天晚上，主角没来。等了十分钟，替补走上台，戏开演了。<bookmark mark='b'/>这时另一边的门开了，主角走了进来，原来只是堵在路上，张口就说台词。<bookmark mark='c'/>一个舞台，两个主角。准备一份备用的，其实是容易的部分。",
    # ------------------------------------------------------------------ the opening
    "A school gives out timetables on the first day, from three tables. A to H, I to Q, R to Z.":
        "开学第一天，学校在三张桌子上发课表。A到H，I到Q，R到Z。<bookmark mark='a'/>今年姓 Smith 的特别多，其中一队排到了门外。<bookmark mark='b'/>于是第二年改按学号的最后一位来分。每一队都一样长。<bookmark mark='c'/>可这下两姐妹排在了不同的队里，妈妈两边都得去。到底该按什么来分？",
    # ------------------------------------------------------------------ the opening
    "A family photo album is in order of date. Ask for last summer, and you have it in seconds.":
        "家里的相册按日期排。要看去年夏天的，几秒钟就能找到。<bookmark mark='a'/>要看奶奶的每一张照片，就得把整本翻一遍。<bookmark mark='b'/>你可以另做一本，每人一页。这样找奶奶很快，可每张新照片都要贴两次。<bookmark mark='c'/>没有哪本相册是最好的。要看大家会来找什么。",
    # ------------------------------------------------------------------ the opening
    "You take a coat to the cleaner's.":
        "你把大衣送去干洗店。<bookmark mark='a'/>你不用站着等。拿一张取衣单就回家，大衣挂在杆子上，等着轮到它。<bookmark mark='b'/>忙碌的周六，杆子上越挂越长；到了周日，又变短。<bookmark mark='c'/>但如果整个星期送来的都比洗好的多，多长的杆子也不够。那么，多忙才算太忙？",
    # ------------------------------------------------------------------ the opening
    "You get two pounds pocket money a week, and your money box holds ten. Anything over that stays with your parents.":
        "你每周有两英镑零花钱，存钱罐最多装十英镑。超出的部分留在爸妈那里。<bookmark mark='a'/>所以你可以攒着，在游乐会上一个下午把十英镑花光。<bookmark mark='b'/>之后又是每周两英镑，再想吃棉花糖也没用。<bookmark mark='c'/>爸妈能算出你最多会花他们多少钱。繁忙的网站也希望对每个访客做到这一点。",
    # ------------------------------------------------------------------ the opening
    "You take a photo of the bus timetable, so you don't have to walk to the stop to read it.":
        "你把公交时刻表拍了下来，这样就不用走到站台去看了。<bookmark mark='a'/>九月份，时刻表改了。照片没有改。<bookmark mark='b'/>你可以每周一重拍一张，这样最多错一个星期。<bookmark mark='c'/>可要是全村的人都在周一早上八点这么做，站台上就挤满了人。",
    # ------------------------------------------------------------------ the opening
    "The salt lives next to the cooker. The fondue set lives in the attic.":
        "盐放在灶台边上。火锅收在阁楼里。<bookmark mark='a'/>台面很小，放在上面的东西随手就能拿到。<bookmark mark='b'/>后来有人送你一台烤面包机，总得有样东西让位。是用得最少的？还是最久没碰过的？<bookmark mark='c'/>选错了，你就得爬上阁楼去拿盐。",
    # ------------------------------------------------------------------ the opening
    "You come to the tills with a full basket. There are twenty of them. Which queue?":
        "你提着满满一篮东西来到收银台。一共二十个。排哪一队？<bookmark mark='a'/>闭着眼睛选，可能正好排在一个买了一个月东西的人后面。<bookmark mark='b'/>把二十队全看一遍，找到最短的，等你走回去，已经有十个人排进去了。<bookmark mark='c'/>有个偷懒的办法，几乎和全看一遍一样好，而且只要看两眼。",
    # ------------------------------------------------------------------ the opening
    "Two friends decide to build a treehouse. One runs to fetch the saw.":
        "两个朋友决定搭一座树屋。一个跑去拿锯子。<bookmark mark='a'/>另一个站在树下，问些烦人的问题。有几个孩子？会一起上去吗？那根树枝有多结实？<bookmark mark='b'/>拿锯子的那位，午饭前就铺好了地板。它能站两个人，可要来五个。<bookmark mark='c'/>好问题比木板便宜。先问哪一个？",
    # ------------------------------------------------------------------ the opening
    "Downloads go through caches near the reader, and an edge cache is only as good as its key.":
        "下载会经过离读者不远的缓存，而边缘缓存好不好用全看它的键。<bookmark mark='a'/>默认的键是整个网址。加一个跟踪参数或签名，对同一本书的三次请求就像三样不同的东西，三次都要回源站。<bookmark mark='b'/>所以把键收拾干净。去掉不影响内容的参数；签名要检查，但不放进键里。一次未命中，两次命中。<bookmark mark='c'/>Vary 头会往键里再加东西。按编码分，只有几个版本。按浏览器分，就有几千个。<bookmark mark='d'/>更好的是把内容的哈希放进网址。那些字节永远不变，所以边缘可以存一年，新版本就用新名字。",
    # ------------------------------------------------------------------ the opening
    "Open connections have to be remembered.":
        "打开的连接是要记住的。<bookmark mark='a'/>每台连接服务器握着成千上万个。要联系一位用户，先查他们在哪台服务器上，再把消息发过去。<bookmark mark='b'/>一台服务器死了，它所有的客户端会同时涌向其他服务器。<bookmark mark='c'/>我们量过后果。一个服务停了十秒，客户端每秒重试一次。它们每秒发来990个请求，而它只能承受一百，直到第119秒才恢复。如果客户端每次多等一会儿，并加上随机量，峰值是381，第69秒就恢复了。<bookmark mark='d'/>所以客户端在随机的时刻回来，服务器停机之前先把自己清空。",
    # ------------------------------------------------------------------ the opening
    "Those two cut the map the same way everywhere.":
        "那两种方法在哪里都用同样的切法。<bookmark mark='a'/>四叉树只在必要的地方切。一个方格里超过三个点就再分，一直重复，于是城里的格子小，海上的格子大。<bookmark mark='b'/>对移动来说，方格不太好用。四个邻居共一条边，另外四个更远，是1.41个格宽。六边形的六个邻居则一样远。<bookmark mark='c'/>所以优步2018年开源的 H3 用六边形铺满地球，有十六种大小，每一级大约是上一级的七分之一。代价是：每种大小都需要十二个五边形，而且小六边形不能严丝合缝地装进大的里。",
    # ------------------------------------------------------------------ the opening
    "Ordered IDs pay off inside the index, which is a B-tree.":
        "有序的编号在索引里见效，索引是一棵B树。<bookmark mark='a'/>往它的最底层放二十万个键，每页一百个。随机的键落得到处都是，把页一分为二，平均只有百分之六十九满：2889页。<bookmark mark='b'/>按时间排的键永远只碰最后一页，所以每页都填得满满的：2000页。<bookmark mark='c'/>更大的差别在内存。最后一万次随机插入碰了2730页，这些都得留在内存里。按顺序的话，只碰了101页。<bookmark mark='d'/>代价是最后一页成了热点，而且每个编号都把自己的诞生时间告诉了所有人。",
    # ------------------------------------------------------------------ the opening
    "Random IDs scatter, and often we want them to sort by time.":
        "随机的编号四处散落，而我们常常希望它们按时间排序。<bookmark mark='a'/>推特2010年的 Snowflake 把一个名字装进64位。41位数着从某个起点开始的毫秒，10位标明机器，12位在同一毫秒内计数。<bookmark mark='b'/>这是七号机器发的三个。两个落在同一毫秒，所以计数器加一。第三个落在下一毫秒，于是时间走一格，计数器又从零开始。<bookmark mark='c'/>41位大约够用七十年，每台机器每毫秒能发4096个编号。除了谁是七号机器，谁也不用和谁商量。<bookmark mark='d'/>2024年标准化的 UUID 第七版用128位做差不多的事：48位时间，再加74位随机数，所以完全不需要机器编号。",
    # ------------------------------------------------------------------ the opening
    "When the leader dies, a follower must take over. First somebody has to notice.":
        "领导者死了，就要有一个跟随者接班。首先得有人发现。<bookmark mark='a'/>跟随者听着心跳，这里是每一百毫秒一次，太久没动静就开始怀疑。多久算太久？在我们抖动的网络上，等150毫秒大约十分之一秒就能发现崩溃，但每小时有250次误报。300毫秒，大约三次。三秒，一次也没有。<bookmark mark='b'/>然后最新的那个跟随者接班，客户端被引到它那里。<bookmark mark='c'/>旧领导者已经接受、却还没传出去的东西，就这么没了。<bookmark mark='d'/>除非每次写入都等一个跟随者确认。那样已接受的就不会丢，代价是每次写入多一个往返。",
    # ------------------------------------------------------------------ the opening
    "Under the shape sits an engine, and it matters as much.":
        "形状下面是引擎，它同样重要。<bookmark mark='a'/>B树在原地修改页。在我们的模拟里，树只有一小部分在内存时，每写一个字节要花大约四十字节的磁盘写入；就算一半以上在内存里，也还要十八。<bookmark mark='b'/>日志结构合并树把写入攒起来，再合并成有序的段。用分层压缩大约是十二，用分级压缩大约是二。<bookmark mark='c'/>代价在读的时候付。分级压缩留下十九个段，要找一个不存在的键就得全查，直到每键十位的布隆过滤器把它降到六分之一个。<bookmark mark='d'/>所以写入繁重的存储，比如 Cassandra 和 RocksDB，都建在 LSM 树上。",
    # ------------------------------------------------------------------ the opening
    "Every design needs somewhere to keep its data, and databases come in a handful of shapes.":
        "每个设计都需要地方放数据，而数据库有那么几种形状。<bookmark mark='a'/>关系数据库存一行行的表，要的时候再连接起来。事先没人想到的问题，它也能回答。<bookmark mark='b'/>键值存储只回答一个问题：这个键的值是什么，非常快，也容易拆分。文档存储把整条嵌套的记录放在一起。<bookmark mark='c'/>宽列存储保存有序的行和稀疏的列，为大量写入而建。图数据库沿着链接一跳一跳地走。时序数据库随时间不断添加数据点，再按窗口汇总。",
    # ------------------------------------------------------------------ the opening
    "Many limiters just count.":
        "很多限流器只是计数。<bookmark mark='a'/>最简单的每分钟一个计数器，到了上限就拒绝。但一分钟末尾来一阵，下一分钟开头再来一阵，两阵都能过：紧挨着就是上限的两倍。<bookmark mark='b'/>在我们的流量上，上限一百，最糟的一分钟放进了138个。<bookmark mark='c'/>把每次到达的时间都记下来是精确的，但很费。滑动窗口计数器只存两个数，按上一个窗口还有多少落在过去一分钟里，来给它的计数加权。<bookmark mark='d'/>这假设到达是均匀的，而突发不是。在我们的流量上，它的平均误差是百分之十五，最差超过百分之百。真实流量温和得多。2017年，Cloudflare 报告每十万个请求里只有三个判断错误。",
    # ------------------------------------------------------------------ the opening
    "The first remedy is to rebuild once.":
        "第一个办法是只重建一次。<bookmark mark='a'/>第一个没命中的请求开始干活，其他想要这个键的都等它的结果。一次查询，而不是几百次。这叫请求合并。<bookmark mark='b'/>脸书在2013年介绍了自己的做法，叫做租约。没命中时，缓存发出一个令牌，每个键最多每十秒一个。其他人等一会儿再试。<bookmark mark='c'/>只有拿着令牌的才能写入值。如果其间这个键被删了，令牌就作废，这也堵上了我们开头说的那个竞争。<bookmark mark='d'/>他们报告说，租约把数据库查询的峰值从每秒一万七千次降到了一千三百次。",
    # ------------------------------------------------------------------ the opening
    "How large must a cache be? In 2002 Che, Tung and Wang found a formula for LRU.":
        "缓存要多大？2002年，Che、Tung 和 Wang 为 LRU 找到了一个公式。<bookmark mark='a'/>能放C样东西的缓存，里面正好是最近被问到的C样不同的东西。把它们出现的那一段请求的长度叫做T。它几乎不变，就当它是固定的。这就是近似的地方。<bookmark mark='b'/>如果某样东西占请求的比例是p，那么T次都没碰到它的概率是一减p的T次方，大约是e的负pT次方。<bookmark mark='c'/>缓存里有C样东西，所以各自在缓存里的概率加起来必须是C，由此定出T。<bookmark mark='d'/>东西在缓存里，请求就命中。所以命中率就是p乘以那个概率，再加起来。",
    # ------------------------------------------------------------------ the opening
    "When the cache is full, something must go.":
        "缓存满了，总得有东西出去。<bookmark mark='a'/>LRU 扔掉最久没用过的。它适应得快，但只要扫过一遍没人再要的东西，就被冲光了。<bookmark mark='b'/>LFU 扔掉用得最少的。口味稳定时很好，但很难忘掉昨天的宠儿。<bookmark mark='c'/>W-TinyLFU 把两者结合起来。新来的先在一个小小的 LRU 窗口里等。只有当它用得比它要挤掉的那个更多，才能进主缓存。次数记在一个小草图里，时不时减半，好让它忘事。<bookmark mark='d'/>我们跑了一次冷键的一次性扫描，LRU 的热门条目马上就回来了。几乎所有损失都是扫描自己的未命中。",
    # ------------------------------------------------------------------ the opening
    "There are four common ways to join a cache to the data behind it.":
        "把缓存接到后面的数据上，常见的有四种方式。<bookmark mark='a'/>最常见的叫旁路缓存：应用先问缓存，没有的话，就自己读数据库，再填进缓存。写的时候，更新数据库，删掉缓存里的副本。<bookmark mark='b'/>读穿透时，由缓存去取。<bookmark mark='c'/>写穿透时，每次写都经过缓存到达数据库，然后才算完成。它从不过时，但每次写都慢一些。<bookmark mark='d'/>写回时，缓存立刻说完成，稍后再写数据库。这很快，但如果它坏了，还没写出去的就丢了。",
    # ------------------------------------------------------------------ the opening
    "Google's balancer, Maglev, uses a table instead of a ring. It was described in 2016.":
        "谷歌的均衡器 Maglev 用一张表代替环，2016年公开。<bookmark mark='a'/>每台服务器对表里的槽位有自己的偏好顺序，由它的名字算出来。<bookmark mark='b'/>它们轮流来，就像两队队长挑人，每次认领自己最喜欢且还空着的槽，直到表填满。把数据包哈希到一个槽，槽里写着服务器的名字。<bookmark mark='c'/>二十台服务器，65537个槽，每台得到3276个，或者多一个。<bookmark mark='d'/>然后我们拿掉一台。它那百分之五的键必须搬，另外还有其余的千分之三左右也搬了，环就不会这样。换来的是，最忙的服务器只比平均多百分之三，而环是百分之十三。",
    # ------------------------------------------------------------------ the opening
    "A load balancer stands in front of many servers, and decides who gets each piece of work. It can look at more or at less.":
        "负载均衡器站在许多服务器前面，决定每份工作交给谁。它可以多看一点，也可以少看一点。<bookmark mark='a'/>四层均衡器只读外面的地址。它转发整个连接，从不看里面的请求。谷歌的 Maglev 就是这样，很便宜。<bookmark mark='b'/>七层均衡器会拆开信封。它解密连接，读每一个请求，所以能按路径选择，能把失败的请求换一台服务器再试，还能逐个请求地均衡。<bookmark mark='c'/>这种控制，每个请求都要多花一份力气。",
    # ------------------------------------------------------------------ the opening
    "No design is free, and a good one says what it gives up.":
        "没有免费的设计，好的设计会说清楚放弃了什么。<bookmark mark='a'/>缓存让读取变快，而一段文本在它的条目有效期内可能是过时的。<bookmark mark='b'/>分片让数据突破一台机器，也让跨分片的问题变得昂贵。对象存储便宜又安全，可现在每段新文本都要写进两个必须一致的系统。<bookmark mark='c'/>把这些都写进一份设计文档：目标，设计，还考虑过什么、为什么落选，以及还不知道什么。然后评审的人就可以和这份文档争论。",
    # ------------------------------------------------------------------ the opening
    "Requirements come in two kinds.":
        "需求有两种。<bookmark mark='a'/>有些说系统做什么：新建一段文本并拿到链接，读取它，让它过期。把它不做什么也说清楚，很有帮助。<bookmark mark='b'/>另一些说做得多好：快，可用，不丢东西。只是词的话，没法检查。<bookmark mark='c'/>所以把它们变成一段时间内的数字。99%的读取在200毫秒以内。30天内99.9%的请求成功。这些叫做服务等级目标。<bookmark mark='d'/>第二条给出错留了每月大约43分钟。这就是你的错误预算，你可以花掉它。",
    # ------------------------------------------------------------------ the opening
    "Look up zebra in a dictionary. You don't open it in the middle. You open it near the end, because you know how words are spread.":
        "在词典里查 zebra。你不会从中间翻开。你会翻到快结尾的地方，因为你知道单词大致怎么分布。<bookmark mark='a'/>要查 aardvark，你几乎不用往里翻。<bookmark mark='b'/>普通的索引可不知道这些。它总是在问：大了还是小了，大了还是小了。<bookmark mark='c'/>一种数据结构，能学会你对词典的这点了解吗？",
    # ------------------------------------------------------------------ the opening
    "Before a new bridge opens, engineers often park a row of loaded lorries on it, and measure how far it sags.":
        "新桥通车之前，工程师常常会让一排满载的卡车停在上面，量一量桥面下沉多少。<bookmark mark='a'/>图纸说它撑得住。他们还是要查，因为在一个安静的早晨发现问题，总好过在第一个繁忙的早晨。<bookmark mark='b'/>我们有一份纸上的设计，还有一张餐巾纸说它撑得住。<bookmark mark='c'/>该把卡车开上去了。",
    # ------------------------------------------------------------------ the opening
    "Are we there yet? <bookmark mark='a'/> Ten minutes later: are we there yet? Most of the answers are no, and it wears everybody out. <bookmark mark='b'/> And if you do arrive just after the question, nobody in the back knows for ten minutes. <bookmark mark='c'/> It would be so much easier if the driver simply spoke up. But on the web, servers were made to answer, never to speak first.":
        "到了没有？<bookmark mark='a'/>十分钟后：到了没有？大多数时候答案都是没有，谁都累。<bookmark mark='b'/>要是刚问完就到了，后座上的人还得过十分钟才知道。<bookmark mark='c'/>如果司机到了就说一声，那该多省事。可在网络上，服务器生来只会回答，从不先开口。",
    # ------------------------------------------------------------------ the opening
    "Put every house in the country in one long line. The rule is that neighbours on the map should be neighbours in the line.":
        "把全国的房子排成长长的一列。规矩是：地图上的邻居，在队伍里也要挨着。<bookmark mark='a'/>从西往东排，队伍里的下一家可能在北边五百公里外。<bookmark mark='b'/>一个镇一个镇地排，会好一些，可在每个镇的边上，总有人和马路对面的人家被隔开。<bookmark mark='c'/>普通的索引恰恰就是这样一列。它能做到多好？",
    # ------------------------------------------------------------------ the opening
    "An art museum keeps a card for every painting: the name, the painter, and the shelf it's on. The cards fit in one drawer.":
        "美术馆给每幅画留一张卡片：画名、画家、放在哪个架子上。所有卡片装得进一个抽屉。<bookmark mark='a'/>没人会把画粘在卡片上。<bookmark mark='b'/>有学者想看画，管理员也不会把它搬到人家家里去。<bookmark mark='c'/>管理员开一张通行证：这扇门，这个架子，到五点为止。大东西待着不动，小东西指向它。",
    # ------------------------------------------------------------------ the opening
    "Two people are selling raffle tickets, one at each door of the hall. Each has a roll that starts at number one.":
        "两个人在卖抽奖券，大厅两个门口各一个。每人手里一卷，都从一号开始。<bookmark mark='a'/>到了晚上开奖，四十七号中奖，两个人站了起来。<bookmark mark='b'/>他们可以共用一卷，在两个门之间跑来跑去。那太慢。<bookmark mark='c'/>或者一个卖单号，另一个卖双号。怎样才能互不询问，又发得出不重复的名字？",
    # ------------------------------------------------------------------ the opening
    "In a theatre, an understudy learns every line of the leading part, and waits in the wings.":
        "在剧院里，替补演员背熟了主角的每一句台词，在侧幕等着。<bookmark mark='a'/>有天晚上，主角没来。焦急地等了十分钟，替补走上台，戏照常开演。<bookmark mark='b'/>这时另一边的门开了，主角走了进来，原来只是堵在路上，张口就说台词。<bookmark mark='c'/>一个舞台，两个主角。准备一份备用的，其实是容易的部分。",
    # ------------------------------------------------------------------ the opening
    "A school gives out timetables on the first day, from three tables. A to H, I to Q, R to Z.":
        "开学第一天，学校在三张桌子上发课表。A到H，I到Q，R到Z。<bookmark mark='a'/>今年姓 Smith 的特别多，其中一队排到了门外。<bookmark mark='b'/>于是第二年改按学号的最后一位来分。每一队都一样长。<bookmark mark='c'/>可这下两姐妹排在了不同的队里，妈妈两边都得去。到底该按什么来分？",
    # ------------------------------------------------------------------ the opening
    "A family photo album is in order of date. Ask for last summer, and you have it in seconds.":
        "家里的相册按日期排。要看去年夏天的，几秒钟就能找到。<bookmark mark='a'/>要看奶奶的每一张照片，就得把整本翻一遍。<bookmark mark='b'/>你可以另做一本，每人一页。这样找奶奶很快，可每张新照片都要贴两次。<bookmark mark='c'/>没有哪本相册是最好的。要看大家会来找什么。",
    # ------------------------------------------------------------------ the opening
    "You take a coat to the cleaner's. Nobody makes you stand there while it's washed.":
        "你把大衣送去干洗店。没人会让你站在那里等它洗完。<bookmark mark='a'/>你拿一张取衣单就回家。大衣和别的衣服一起挂在杆子上，等着轮到它。<bookmark mark='b'/>忙碌的周六，杆子上越挂越长；到了周日，又变短。<bookmark mark='c'/>但如果整个星期送来的都比洗好的多，多长的杆子也不够。那么，多忙才算太忙？",
    # ------------------------------------------------------------------ the opening
    "You get two pounds pocket money a week, and your money box holds ten. Anything over that stays with your parents.":
        "你每周有两英镑零花钱，存钱罐最多装十英镑。超出的部分留在爸妈那里。<bookmark mark='a'/>所以你可以攒着，在游乐会上一个下午把十英镑花光。<bookmark mark='b'/>之后又是每周两英镑，再想吃棉花糖也没用。<bookmark mark='c'/>爸妈能算出你最多会花他们多少钱。繁忙的网站也希望对每个访客做到这一点。",
    # ------------------------------------------------------------------ the opening
    "You take a photo of the bus timetable, so you don't have to walk to the stop to read it.":
        "你把公交时刻表拍了下来，这样就不用走到站台去看了。<bookmark mark='a'/>九月份，时刻表改了。照片没有改。<bookmark mark='b'/>你可以每周一把照片删掉，重新拍一张。这样最多错一个星期。<bookmark mark='c'/>可要是全村的人都在周一早上八点这么做，站台上就挤满了人。",
    # ------------------------------------------------------------------ the opening
    "The salt lives next to the cooker. The fondue set lives in the attic. Nobody planned it, but it's the right way round.":
        "盐放在灶台边上。火锅收在阁楼里。没有人规划过，但这样正好。<bookmark mark='a'/>台面很小，放在上面的东西随手就能拿到。<bookmark mark='b'/>后来有人送你一台烤面包机，总得有样东西让位。是用得最少的？还是最久没碰过的？<bookmark mark='c'/>选错了，你就得爬上阁楼去拿盐。",
    # ------------------------------------------------------------------ the opening
    "You come to the tills with a full basket. There are twenty of them. Which queue?":
        "你提着满满一篮东西来到收银台。一共二十个。排哪一队？<bookmark mark='a'/>闭着眼睛选，可能正好排在一个买了一个月东西的人后面。<bookmark mark='b'/>把二十队全看一遍，找到最短的，等你走回去，已经有十个人排进去了。<bookmark mark='c'/>有个偷懒的办法，几乎和全看一遍一样好，而且只要看两眼。",
    # ------------------------------------------------------------------ the opening
    "Two friends decide to build a treehouse. One runs to fetch the saw.":
        "两个朋友决定搭一座树屋。一个跑去拿锯子。<bookmark mark='a'/>另一个站在树下，问些烦人的问题。有几个孩子？会一起上去吗？那根树枝有多结实？<bookmark mark='b'/>拿锯子的那位，午饭前就铺好了地板。它能站两个人，可要来五个。<bookmark mark='c'/>好问题比木板便宜。先问哪一个？",
    # ------------------------------------------------------------------ the opening
    "Ten million people want to use your website every day. How many computers do you need?":
        "每天有一千万人想用你的网站。你需要多少台计算机？<bookmark mark='a'/>一台？<bookmark mark='b'/>一百台？<bookmark mark='c'/>一整栋楼？<bookmark mark='d'/>多数人连哪个更接近都说不上来。但只要五分钟，一支笔，一张餐巾纸的背面，你就能算出来。",
    # ------------------------------------------------------------------ s01_hook
    "Every design begins on a napkin. <bookmark mark='a'/>":
        "每个设计都从一张餐巾纸开始。<bookmark mark='a'/>假设每天有1000万人使用一项服务，每人20次：就是2亿个请求。<bookmark mark='b'/>一天有86400秒，"
        "所以平均下来大约是每秒2300个请求。<bookmark mark='c'/>流量并不平稳：晚高峰可能是平均值的3倍，接近每秒7000个。<bookmark mark='d'/>如果每11个请求中有1个是写，"
        "那就是每秒大约200次写。<bookmark mark='e'/>每次写2千字节，保存5年，存3份，大约是200太字节。<bookmark mark='f'/>而高峰时的读每秒要搬运十几兆字节。5分钟的算术，"
        "我们就知道这需要一个集群，而不是一台笔记本电脑，但也用不着一整个数据中心。",
    "Napkin arithmetic needs a few numbers in your head.":
        "做餐巾纸算术，脑子里得装着几个数。<bookmark mark='a'/>一次内存访问大约需要100纳秒。从内存读取1兆字节，大约10微秒；从固态硬盘随机读一次，大约100微秒。数据中心内部的一次往返，大约半毫秒。"
        "机械硬盘的一次寻道，10毫秒；横跨一个大陆的一次往返，50到100毫秒。<bookmark mark='b'/>还有几个换算：2的10次方大约是1000，一天大约是10万秒，一年是 π 乘以10的7次方秒。"
        "这些都是数量级，依照 Jeff Dean 和 Peter Norvig 让它们出名的那些列表；要点是误差在几倍以内。",
    "A large system is assembled from a small set of blocks.":
        "一个大型系统由一小套构件组装而成。<bookmark mark='a'/>负载均衡器、缓存、限流器和队列；分片和副本；标识符、大对象存储和内容分发，以及地图的索引。"
        "<bookmark mark='b'/>每个构件都有它自己的数学，其中很多来自前面的部分：能平稳地重新平衡的哈希，扛得住缓存击穿的缓存，其实是伪装起来的令牌桶的限流器，无需任何协调就能按时间排序的标识符，"
        "以及把地图变成一列键的曲线。",
    "This is Part 48 of Computer Science, Built, the first of two":
        "这是计算机科学，从零搭建，第48部分，也是讲系统设计的两部分中的第一部分。<bookmark mark='a'/>我们会先估算，再设计；用 Maglev 哈希和两个随机选择来均衡负载；用 Che 近似预测缓存的命中率，"
        "并用一个准入过滤器胜过 LRU；扛过缓存击穿；用令牌桶限流；分片、复制，以及给事物命名；用空间填充曲线把地图变成键；最后对作为服务的那项任务做负载测试。",
    # ------------------------------------------------------------------ s02_method
    "Chapter one. How a design is made.":
        "第一章：设计是怎样做出来的。",
    "A design is a sequence of decisions, made in order.":
        "设计是一连串按顺序做出的决策。<bookmark mark='a'/>首先是需求：系统必须做什么，以及做得多好。然后是容量模型、数据，以及接口。<bookmark mark='b'/>只有到这时，才是高层设计、"
        "对其中风险最大的部分的深入剖析、权衡取舍，以及一份书面文档。<bookmark mark='c'/>这不是瀑布：一次深入剖析推翻了一个估算，就会把你送回去。我们会带着一个小服务走完这个过程，一个 pastebin，"
        "也就是文本粘贴服务：存下一段文本，得到一个链接。",
    "Requirements come in two kinds. <bookmark mark='a'/>":
        "需求分两种。<bookmark mark='a'/>一种说系统做什么：创建一个粘贴并得到链接，读取它，让它过期。<bookmark mark='b'/>另一种说做得多好：快、随时可用、什么都不丢。光是这些词，没法检验。<bookmark mark='c'/>所以把它们变成一段时间里的数字。百分之九十九的读取在两百毫秒以内。三十天里，百分之九十九点九的请求成功。这叫服务级目标。<bookmark mark='d'/>第二条每个月留出大约四十三分钟，可以出错。这就是你的错误预算，你可以花掉它。",
    'f"Next, the capacity model: the hook\'s napkin,':
        "接下来是容量模型：把开场的餐巾纸变成决策。<bookmark mark='a'/>高峰时大约每秒7000个请求。如果一台服务器能处理1000个，并按第31部分的建议让它保持一半忙，"
        "那就是负载均衡器后面的{servers_needed(n)}台服务器。<bookmark mark='b'/>每秒大约200次写，高峰时600次：一个主数据库，再加上用于读的副本。每次写对应10次读：缓存值得占一席之地。"
        "<bookmark mark='c'/>200太字节装不进一台机器：把记录分片，把文本放进大对象存储。<bookmark mark='d'/>每秒十几兆字节只是一条千兆链路的十分之一：不是问题所在。",
    "Then the data model. <bookmark mark='a'/> A paste is a":
        "然后是数据模型。<bookmark mark='a'/>一个粘贴是一条记录：一个标识符、一个所有者、创建时间和过期时间、它的大小，以及它的文本存放的位置。它总是按标识符读取，所以一个键值存储就够了。"
        "<bookmark mark='b'/>然后是接口。创建粘贴时带上一个幂等键，这是第43部分的手段，这样重试的请求就不会创建出两个。<bookmark mark='c'/>读取一个已过期的粘贴，回答的是“已失效”，"
        "而不是“找不到”。<bookmark mark='d'/>而列出一个用户的粘贴时，返回一个游标而不是页码，这样列表在变化时也保持正确。",
    "Only now, the high-level design. <bookmark mark='a'/>":
        "直到现在，才是高层设计。<bookmark mark='a'/>客户端到达一个负载均衡器，它把请求分散到无状态的应用服务器上。这些服务器通过缓存来读，把记录保存在一个分片的键值存储里，把文本放进大对象存储。"
        "<bookmark mark='b'/>每个方框都藏着问题，深入剖析先处理风险最大的。每个请求由哪台服务器接？没有中央计数器，标识符怎么生成？一个热门条目过期、1000个请求同时未命中时，会发生什么？用哪个键来分散分片？"
        "这一部分剩下的内容会依次回答每个问题。",
    "No design is free, and a good one says what it gives up.":
        "没有不要代价的设计，好的设计会说清楚它放弃了什么。<bookmark mark='a'/>缓存让读取变快，而一个粘贴在它的缓存条目存活期间，都可能是旧的。<bookmark mark='b'/>分片让数据超出一台机器，也让跨分片的问题变得昂贵。大对象存储便宜又安全，可现在每个新粘贴都要写进两个必须一致的系统。<bookmark mark='c'/>把这一切写进一份设计文档：目标、设计、你还考虑过什么、它们为什么落选，以及你还不知道什么。这样，评审的人就可以跟文档争论。",
    # ------------------------------------------------------------------ s03_balancing
    "Chapter two. Load balancing.":
        "第二章：负载均衡。",
    "A load balancer stands in front of many servers and decides":
        "负载均衡器站在许多服务器前面，决定每份工作交给哪一台。它可以在两个层次上做决定。<bookmark mark='a'/>四层均衡器只读取地址和端口，转发整条 TCP 连接；它从来看不到里面的请求。"
        "Google 的 Maglev 和 Linux 的 IPVS 就是这样工作的，它们很廉价。<bookmark mark='b'/>七层均衡器，比如 NGINX、Envoy 或 HAProxy，会终结连接、解密它，"
        "并读取每个 HTTP 请求，所以它能按路径路由，把失败的请求放到另一台服务器上重试，并且逐个请求而不是逐条连接地均衡。<bookmark mark='c'/>这种控制要在每个请求上付出工作。",
    'f"<bookmark mark=\'a\'/> To compare policies we':
        "<bookmark mark='a'/>为了比较各种策略，我们模拟了{b['servers']}台服务器，负载为百分之{100 * b['load']:.0f}。随机选择让每台服务器各有一个随机的队列，"
        "也就是第31部分的单服务器队列，平均为10个服务时间，尾部接近50个。<bookmark mark='b'/>轮询让每台服务器的到达均匀地间隔开，大约把两者都减半。<bookmark mark='c'/>两个选择的力量，"
        "来自第20部分：随机挑两台服务器，加入较短的那个队列。平均值降到3以下，尾部降到{P['two choices']['p99']:.0f}。<bookmark mark='d'/>询问每一台服务器，"
        "也就是理想形式的最少连接，效果还要更好，但需要每个队列的最新计数；当均衡器很多而计数过时时，所有请求都会涌向同一台看起来空闲的服务器。两个选择只需要看两眼，而且避免了一拥而上。",
    "Sometimes the same key must reach the same server: a user's":
        "有时同一个键必须到达同一台服务器：一个用户的会话，或者缓存的一个分片。<bookmark mark='a'/>把键的哈希对服务器数目取模就能做到，直到有一台服务器离开；那时大部分键都会移动。"
        "<bookmark mark='b'/>第39部分的一致性哈希把服务器和键都放在一个环上。一个键属于顺时针方向的下一台服务器，而每台服务器占据许多个点，即虚拟节点，以便把各段弧拉平。"
        "<bookmark mark='c'/>移除一台服务器，只有它自己的键会移动，每个都移到它顺时针方向的邻居。其余一切都留在原处。",
    "Google's Maglev balancer, described by Eisenbud and":
        "Google 的 Maglev 均衡器，由 Eisenbud 和同事在2016年描述，用一张查找表取代了环。<bookmark mark='a'/>每个后端从它名字的两个哈希值，推导出它自己对表中各个槽位的偏好顺序。"
        "<bookmark mark='b'/>各后端轮流行动，每个都认领它最偏好的、仍然空闲的槽位，直到表被填满。一个数据包的哈希选出一个槽位，槽位指明后端。"
        "<bookmark mark='c'/>有20个后端和65537个槽位时，每个后端拥有3276个槽位，或者多一个。<bookmark mark='d'/>然后我们移除了一个。它那百分之5的键必须移动；"
        "Maglev 还移动了其他键中的三分之一个百分点，而环没有。作为回报，它最忙的后端只比平均值多承担百分之3，而环是百分之13。",
    "A balancer must also know which servers are healthy.":
        "均衡器还必须知道哪些服务器是健康的。<bookmark mark='a'/>主动健康检查每隔几秒探测一次每台服务器。连续失败几次之后，服务器被摘除；连续成功几次之后，它就回来。"
        "<bookmark mark='b'/>被动检查则观察真实流量。Envoy 把这叫作异常点驱逐（outlier ejection）：一台连续返回错误的服务器会被驱逐一段时间，而每次再犯，驱逐的时间就更长。"
        "<bookmark mark='c'/>两点注意。给可被驱逐的服务器比例设一个上限，这样一个出了故障的检查就不会把整个机群清空。<bookmark mark='d'/>还要记住第39部分："
        "一台慢的服务器往往比一台死掉的更糟，所以要监视延迟，而不只是错误。",
    # ------------------------------------------------------------------ s04_caching
    "Chapter three. Caching: where, and what to keep.":
        "第三章：缓存——放在哪里，保留什么。",
    "A cache keeps a copy of an answer closer to whoever asks,":
        "缓存把一份答案的副本放在离提问者更近的地方，而每一跳都有放缓存的位置。<bookmark mark='a'/>浏览器保存响应，只要第42部分的 Cache-Control 头允许；内容分发网络把它们保存在边缘，靠近用户。"
        "<bookmark mark='b'/>反向代理保存由许多用户共享的完整响应。应用程序保存对象和查询结果，放在它自己的内存里，或者放在 Redis 或 Memcached 里。"
        "<bookmark mark='c'/>而数据库把它的表和索引的页保存在缓冲池里。<bookmark mark='d'/>每一次命中都让这段旅程提前结束；每一层都是又一份可能过时的副本。",
    "There are four common ways to connect a cache to the data":
        "把缓存和它背后的数据连接起来，常见的方式有四种。<bookmark mark='a'/>旁路缓存（cache-aside）最常见：应用程序先问缓存，未命中时就读数据库，并亲自填充缓存；写的时候，它更新数据库，"
        "并删除缓存中的副本。<bookmark mark='b'/>在读穿透（read-through）中，由缓存自己负责加载。"
        "<bookmark mark='c'/>写穿透（write-through）把每次写经过缓存送到数据库，然后才确认：永远不会过时，但每次写都更慢。"
        "<bookmark mark='d'/>写回（write-back）立即确认，稍后再写数据库，就像第9部分的处理器缓存那样：很快，但它还没写出去的东西，一旦它出故障就丢了。",
    "When the cache is full, something must go. <bookmark":
        "缓存满了，总得扔掉点什么。<bookmark mark='a'/>LRU 扔掉最久没用过的。它适应得很快，但只要把没人会再要的东西扫一遍，它就被冲干净了。<bookmark mark='b'/>LFU 扔掉用得最少的。昨天的热门，它迟迟忘不掉。<bookmark mark='c'/>W-TinyLFU 把两者合在一起。新来的先在一个小小的 LRU 窗口里等。只有当它被用的次数超过它要挤走的那一项，才能进入主缓存。次数记在一个小草图里，时不时减半，好让它遗忘。<bookmark mark='d'/>我们用冷门的键做了一次性扫描，LRU 的热门条目马上就回来了。几乎全部的损失，都是扫描自己没有命中。",
    "How large must a cache be? In 2002 Che, Tung and Wang gave":
        "缓存必须有多大？2002年，Che、Tung 和 Wang 给 LRU 推导出一个公式。<bookmark mark='a'/>一个有 C 个条目的 LRU 缓存，恰好保存最近那一段请求里的所有项，"
        "这一段请求里刚好出现了 C 个不同的项。把这一段的长度叫作 T，并假设它几乎不变：这就是那个近似。<bookmark mark='b'/>如果项 i 占请求的比例是 p i，"
        "那么它在这 T 个请求中一次都没出现的概率是1减 p i 的 T 次方，大约是 e 的负 p i T 次方。<bookmark mark='c'/>缓存保存 C 个项，所以各项被缓存的概率加起来等于 C，这就确定了 T。"
        "<bookmark mark='d'/>一个请求命中，当且仅当它的项被缓存了，所以命中率就是 p i 乘以那个概率的总和。",
    'f"Now the measurement: a catalogue of {c[\'items\']:,}':
        "现在来测量：一个有{c['items']:,}个项的目录，热度服从齐普夫分布，共{c['requests']:,}个请求。<bookmark mark='a'/>随着缓存增大到10倍、再增大到10倍，"
        "LRU 的命中率稳步上升：{r1['size']}个条目时是百分之{pct(r1['lru'])}，1000个时是百分之{pct(by[1000]['lru'])}，1万个时是百分之{pct(r4['lru'])}。"
        "<bookmark mark='b'/>Che 的公式就压在它上面，在每种大小下相差都不到半个百分点。<bookmark mark='c'/>按频率做得更好：1000个条目时，"
        "TinyLFU 和 LFU 分别达到百分之{pct(by[1000]['tinylfu'])}和百分之{pct(by[1000]['lfu'])}，接近最好的固定集合，即最热门的1000个项，"
        "后者是百分之{pct(by[1000]['optimal_static'])}。<bookmark mark='d'/>所以目录的百分之1就服务了超过三分之一的请求，而这个公式让你在购买内存之前就知道缓存该多大。",
    # ------------------------------------------------------------------ s05_invalidation
    "Chapter four. Caching: staleness and stampedes.":
        "第四章：缓存——过时与击穿。",
    "A line usually credited to Phil Karlton says there are only":
        "一句通常被归于 Phil Karlton 的话说，计算机科学里只有两件难事：缓存失效，和给事物命名。<bookmark mark='a'/>写的时候通常的规则是：先更新数据库，再删除缓存中的副本，而不是更新它，"
        "因为两次更新可能以错误的顺序到达缓存。<bookmark mark='b'/>即使是删除也有竞态。一个读者未命中，从数据库读到了旧值。<bookmark mark='c'/>在它存入这个值之前，一个写者提交了一个新值，"
        "并删除了这个键。<bookmark mark='d'/>然后读者的那次写入才落地。缓存里是旧值，数据库里是新值，再也没有什么能把它移除，<bookmark mark='e'/>除了它的存活时间（TTL）。",
    "A time to live puts a bound on how wrong a cache can be.":
        "存活时间给缓存可能错得多离谱设了一个界。<bookmark mark='a'/>数据库在写的那一刻就变了。缓存中的副本继续提供旧值，直到它过期。<bookmark mark='b'/>所以完全不做失效时，"
        "一个值至多过时一个 TTL；而做了失效，TTL 仍然能兜住竞态漏过去的一切。<bookmark mark='c'/>有一个陷阱。在一次重启或一次部署之后一起填充的键，也会一起过期，并同时未命中。"
        "给每个 TTL 加上一点随机抖动，就能把过期时间分散开。",
    "Expiry has a second danger, for a key that is hot. <bookmark":
        "过期还有第二个危险，针对的是热键。<bookmark mark='a'/>在我们的实验中，一个键每秒被请求200次，存活60秒，重建需要2秒。<bookmark mark='b'/>它过期时，这2秒内的每个请求都未命中，"
        "而且每一个都去重建同一个值。<bookmark mark='c'/>在5分钟里，4次过期引起了1603次重建，最多的一秒有223次，全部压在数据库上。<bookmark mark='d'/>这就是惊群效应，也叫缓存击穿："
        "缓存自己的过期，把全部负载对准了它本来要保护的存储。",
    "The first remedy is to rebuild once. <bookmark mark='a'/>":
        "第一个办法是只重建一次。<bookmark mark='a'/>第一个没命中的请求去做这件事，其他想要同一个键的都等结果。一次查询，而不是几百次。这叫请求合并。<bookmark mark='b'/>Facebook 在2013年介绍了它的版本，叫作租约。没命中时，缓存发出一个令牌，每个键最多每十秒发一个。其他人等一会儿再试。<bookmark mark='c'/>只有拿着令牌的人才能写入这个值。如果键在这期间被删除，令牌就作废，我们一开始遇到的竞争也就堵住了。<bookmark mark='d'/>他们报告说，租约把数据库查询的峰值从每秒一万七千次降到了一千三百次。",
    "The second remedy avoids the miss altogether: refresh a":
        "第二种补救办法干脆避免未命中：在过期前一点点，随机地刷新。<bookmark mark='a'/>按照 Andrea Vattani、"
        "Flavio Chierichetti 和 Keegan Lowenstein 的规则，每个请求抽一个均匀随机数，如果当前时间减去重建时间乘以 β 再乘以这个数的对数，已经超过了过期时间，就提前重新计算。"
        "<bookmark mark='b'/>均匀随机数的对数取负，服从指数分布，所以一个在过期前 r 秒到来的请求，触发的概率随着过期临近而急剧上升。<bookmark mark='c'/>每秒200个请求时，"
        "触发次数的期望值在过期前大约12秒达到1。<bookmark mark='d'/>一个请求去刷新，其他所有请求继续命中旧值。在同样的实验中：6次重建，而不是1600次，没有未命中，每秒从不超过1次。",
    # ------------------------------------------------------------------ s06_limits
    "Chapter five. Rate limiting.":
        "第五章：限流。",
    "A rate limiter protects a service from callers who send too":
        "限流器保护一项服务，免受发送过多请求的调用者影响。<bookmark mark='a'/>最常见的是令牌桶。令牌以稳定的速率 ρ 滴进一个桶里，最多装到深度 σ。每个请求取走一个令牌；如果桶是空的，请求就被拒绝，"
        "返回第43部分的状态码429。<bookmark mark='b'/>一阵突发会立刻通过，最多 σ 个请求，这里是20个。<bookmark mark='c'/>然后桶干了，只有速率允许的部分能通过，每分钟100个。"
        "<bookmark mark='d'/>在我们的突发测试流量上，10分钟内1088个请求，它放行了766个。",
    "The token bucket is also a guarantee. <bookmark mark='a'/>":
        "令牌桶也是一种保证。<bookmark mark='a'/>取任意一段长度为 s 的区间。区间开始时，桶里至多有 σ 个令牌；区间之中，至多再到达 ρ 乘以 s 个；而每个被放行的请求花掉一个。"
        "<bookmark mark='b'/>所以任意区间内放行的数目至多是 σ 加 ρ s，一条直线，最贪婪的合规发送者就沿着它走。<bookmark mark='c'/>我们检查了自己轨迹中长度不超过10秒的每一个区间："
        "没有一个越过这条线。<bookmark mark='d'/>1991年，Rene Cruz 在这样的包络之上建立了网络演算。包络可以相加，所以一个由受限客户端供给的服务，有一个可以据此确定规模的最坏情况。"
        "漏桶则把超出的部分排进队列，并稳定地排出：它做的是平滑，而令牌桶做的是拒绝。",
    "A token bucket stores two numbers per caller. <bookmark":
        "令牌桶为每个调用者存两个数。<bookmark mark='a'/>通用信元速率算法（GCRA）来自 ATM 网络，只存一个：下一个请求的理论到达时间。"
        "<bookmark mark='b'/>每个被放行的请求把它往前推一个间隔 T。一旦它超前时钟超过容差 τ，请求就被拒绝，直到时钟追上来。<bookmark mark='c'/>当 τ 等于 σ 减1个间隔时，"
        "它放行的恰好就是令牌桶放行的，而每个键在共享存储里只需一个时间戳。",
    "Many limiters count instead. <bookmark mark='a'/> The":
        "许多限流器改为计数。<bookmark mark='a'/>最简单的为每分钟保留一个计数器，一旦达到上限就拒绝请求。但一个窗口末尾的一阵突发，加上下一个窗口开头的另一阵，都会通过：一分钟之内达到上限的两倍。"
        "<bookmark mark='b'/>在我们的轨迹上，上限为100时，最糟的一分钟放行了138个。<bookmark mark='c'/>滑动日志保存每一个时间戳，精确但昂贵。滑动窗口计数器只存两个数："
        "它按最近这一分钟仍覆盖了上一个窗口的多少，来给上一个窗口的计数加权。<bookmark mark='d'/>这假设上一个窗口里的请求分布均匀，而突发并不均匀：与精确计数相比，我们轨迹上的平均误差是百分之15，"
        "最大的超过百分之100。在真实流量上，它的表现要好得多：2017年，Cloudflare 报告在10万个请求中只有3个错误的决定。",
    "A fleet needs one limit per caller across all its servers.":
        "一个机群需要对每个调用者在所有服务器上施加同一个限额。<bookmark mark='a'/>精确的答案是一个共享计数器，每个请求都在 Redis 之类的存储里做一次原子递增。每次都要花一次往返。"
        "<bookmark mark='b'/>最便宜的办法是拆分限额：N 台服务器中的每一台执行它那一份，不做任何协调，但当一个调用者的流量分布不均时就不公平。<bookmark mark='c'/>介于两者之间的，"
        "是在本地计数，并每隔一段时间共享计数，接受一个随间隔增大的超额。对数以百万计的键，第20部分的 Count-Min 草图只会高估，所以它的错误偏向拒绝。<bookmark mark='d'/>无论你选哪种，"
        "都要礼貌地拒绝：返回429，并提示何时重试。",
    # ------------------------------------------------------------------ s07_async
    "Chapter six. Queues and asynchrony.":
        "第六章：队列与异步。",
    "Some work need not happen while the caller waits: resizing":
        "有些工作不必在调用者等待时完成：缩放一张图片，或者发送一封电子邮件。<bookmark mark='a'/>Web 层记下请求，把一个作业放进队列，并立即用第43部分的202，即“已接受”，作答。"
        "工作进程按自己的节奏取作业。<bookmark mark='b'/>现在一阵突发会填满队列，然后队列慢慢排空。队列把一个速率问题变成了一个延迟问题。<bookmark mark='c'/>但前提是，平均而言，"
        "工作进程跟得上：队列吸收的是突发，绝不是缺口。<bookmark mark='d'/>作为回报，调用者从不等待缓慢的工作，失败的作业可以从队列里重试，而生产者和消费者可以分别扩展。",
    "How long is the delay? Part 31 answered that. <bookmark":
        "延迟有多长？第31部分回答过。<bookmark mark='a'/>到达随机、作业大小也随机时，在系统中的平均时间是1除以1减利用率，以服务时间为单位：半负载时是2，百分之90时是10，百分之95时大约是21。"
        "<bookmark mark='b'/>最慢的百分之1更糟：百分之90时是48个服务时间。<bookmark mark='c'/>而波动的代价和负载一样大。在百分之80时，大小完全相同的作业平均等待3个服务时间；"
        "大小服从指数分布的，等5个；大小的波动再大10倍的，等22个。<bookmark mark='d'/>所以设计要留出余量，并且监视作业在队列中等了多久，而不只是工作进程有多忙。",
    "Not all jobs are equally urgent. <bookmark mark='a'/> Keep":
        "并非所有作业都同样紧急。<bookmark mark='a'/>保留分开的队列：一个交互式队列，放有人在等的工作；一个批处理队列，这样大量的批处理工作就无法耽误一个正在等待的用户。"
        "<bookmark mark='b'/>不过，严格的优先级可能让低优先级队列永远饿着。所以工作进程按权重服务各个队列，比如从一个队列取4个，再从另一个取1个；或者让作业等得越久，优先级就越高。"
        "<bookmark mark='c'/>顺序和速度同样重要。第31部分在百分之80的负载下模拟了重尾的作业：先来先服务平均花26个服务时间；先服务剩余时间最短的作业，只花2个。",
    "Queues also carry work for later. <bookmark mark='a'/> A":
        "队列也承载稍后要做的工作。<bookmark mark='a'/>一个延迟作业，比如明天的一条提醒或者6点钟的一份摘要，按它的到期时间存放在一个有序集合或一个时间轮里，再由一个轮询器把已经到期的作业移到就绪队列。"
        "<bookmark mark='b'/>重试也是延迟作业。每次失败之后，作业等待的时间是上一次的两倍，1秒、2秒、4秒、8秒，而实际的延迟是在这个值以下随机抽取的，这样一起失败的作业就不会一起重试。"
        "<bookmark mark='c'/>最后一次尝试之后，作业进入死信队列，由人来查看。而且因为一个作业可能运行两次，每个作业都必须是幂等的，正如第43部分所坚持的。",
    "How many workers? Little's law says the number of jobs in":
        "需要多少个工作进程？利特尔法则说，正在服务中的作业数，等于到达率乘以每个作业所需的时间。<bookmark mark='a'/>取餐巾纸上的每秒210次写，并假设每次写启动一个耗时半秒的作业。平均而言，"
        "有105个工作进程在忙。<bookmark mark='b'/>再加上余量，按百分之70的利用率运行：一个有150个工作进程的池。一个共享队列供给许多工作进程，比许多个小队列能跑得更满：这是 Erlang 的汇聚效应。"
        "<bookmark mark='c'/>按等待最久的那个作业的等待时间来扩展工作池，而不是按处理器负载，并给队列设上限，这样过载就会被尽早拒绝。"
        "<bookmark mark='d'/>第49部分会用这种方式确定整个系统的规模，第50部分会决定它们可以承诺什么样的等待。",
    # ------------------------------------------------------------------ s08_storage
    "Chapter seven. Choosing storage.":
        "第七章：选择存储。",
    "Every design needs somewhere to keep its data, and databases":
        "每个设计都需要一个存放数据的地方，而数据库有屈指可数的几种形态。<bookmark mark='a'/>关系数据库保存由行组成的表，在被要求时把它们连接起来，带有事务，还有一个能回答谁都没预料到的问题的查询规划器，"
        "正如第35部分所展示的。<bookmark mark='b'/>键值存储回答一个问题，这个键对应的值，非常快，并通过拆分键来扩展。文档数据库把一整条嵌套的记录保存在一起。<bookmark mark='c'/>宽列存储，"
        "仿照 Google 的 Bigtable，保存由稀疏列组成的有序行，专为大量写入而建。图数据库沿着边一跳又一跳地走；时序数据库追加带时间戳的点，并在窗口上对它们做汇总。",
    "The shape that fits is the one that matches the questions":
        "合适的形态，是与你将要提出的问题相匹配的那个，所以先列出访问模式。<bookmark mark='a'/>拿一个分析型问题来说，涉及100万行、16列：凡是第7列小于100的地方，把第3列加起来。"
        "<bookmark mark='b'/>行存储把每一行保存在一起，所以这次扫描要把全部16列都拖过内存，共128兆字节。<bookmark mark='c'/>列存储把每一列保存在一起，只读取它需要的那两列，16兆字节。"
        "在第35部分的测量中，列扫描用了4毫秒，而行扫描用了14毫秒。<bookmark mark='d'/>行适合取出和更新整条记录；列适合在非常多的记录上扫描少数几个字段。",
    "Under the shape sits an engine, and it matters as much.":
        "形态下面是引擎，它同样重要。<bookmark mark='a'/>B 树直接在原处修改页面。在我们的模拟里，当内存只装得下树的一小部分时，每写一个字节，磁盘大约要写四十个字节；就算一半以上都在内存里，也还要十八个。<bookmark mark='b'/>日志结构合并树先把写入攒起来，再一段一段有序地合并。分层合并大约要十二个，分级合并大约两个。<bookmark mark='c'/>代价在读的时候付。分级合并时，找一个不存在的键要查十九段；有了每键十位的布隆过滤器，就降到六分之一段。<bookmark mark='d'/>所以写得很多的存储，比如 Cassandra 和 RocksDB，都建立在 LSM 树上。",
    "A data model also decides where each fact lives. <bookmark":
        "数据模型还决定每个事实存放在哪里。<bookmark mark='a'/>规范化的设计把每个事实只存一次：作者的名字存在用户表里，显示一个粘贴的页面把两张表连接起来。"
        "<bookmark mark='b'/>反规范化的设计把名字复制进每个粘贴，这样一次读就是一次查找，不需要连接；键值存储和文档数据库需要这样，因为它们不擅长连接。<bookmark mark='c'/>代价转移到写上。"
        "作者改名时，规范化的表只更新一行；而那些副本必须全部找出来重写，漏掉的副本就是错的。<bookmark mark='d'/>所以为占主导的读而复制，并保留单一的事实来源，用来重建这些副本。",
    "Then index for the access patterns, with Part 35's B-trees.":
        "然后按访问模式建索引，用第35部分的 B 树。<bookmark mark='a'/>每个节点400个键时，10亿行只需要4层，所以一次查找就是寥寥几次页读取。<bookmark mark='b'/>行放在哪里也很重要。"
        "在第35部分的词表里，从 whale 到 whales 的范围匹配了1704行。通过二级索引，它们分布在966个不同的页上；<bookmark mark='c'/>按索引顺序存储时，只在18个页上。"
        "<bookmark mark='d'/>但每个索引都是一次押注。每个索引都是每次插入时要多更新的一个结构，也是要多保持温热的一份内存。为你会问的问题建索引，别的一概不建。",
    # ------------------------------------------------------------------ s09_sharding
    "Chapter eight. Sharding.":
        "第八章：分片。",
    "Sharding splits a dataset across machines, and the choice":
        "分片把一个数据集拆分到多台机器上，而最重要的选择是分片键。<bookmark mark='a'/>范围分区给每个分片一段连续的键，就像 Bigtable 用它的 tablet 那样。但如果键随时间增长，"
        "每个新行都落在最后一个分片上，一台机器承担全部写入。<bookmark mark='b'/>哈希分区按哈希值把键打散，这是第17部分的技巧，能把写入均匀地分散开。<bookmark mark='c'/>代价是顺序。"
        "一次范围扫描，在按范围分区的表上只涉及一个分片，在按哈希分区的表上却涉及每个分片。<bookmark mark='d'/>许多系统折中：对一个前缀做哈希，比如用户，并在它之内保持行有序。",
    "Even a perfect hash cannot split a single key. <bookmark":
        "即使是完美的哈希，也拆不开单个键。<bookmark mark='a'/>在第39部分的模拟中，100万个键被哈希到100个分片上，请求服从齐普夫定律。热度均匀时，最忙的分片承担平均值的1.04倍。"
        "<bookmark mark='b'/>齐普夫指数为1时，单是最热的那个键就占全部请求的百分之7，它所在的分片接近平均值的8倍；指数为1.2时，几乎是20倍。这就是名人问题：一个账号，被数百万人关注。"
        "<bookmark mark='c'/>解决办法是拆分热点键本身。给最热的10个键中的每一个加上20个后缀之一，读的时候再把各片合并起来。<bookmark mark='d'/>指数为1时，"
        "最忙的分片降到平均值的2倍以下。第49部分的信息流会再次遇到名人。",
    "Data grows, and shards must split or move. <bookmark":
        "数据会增长，分片必须拆分或迁移。<bookmark mark='a'/>按机器数目取模来哈希，就是第二章的那个陷阱。在第39部分的测量中，从10台机器增加到11台，移动了百分之91的键，而理想值是十一分之一；"
        "环移动的不到百分之9。<bookmark mark='b'/>许多系统则在一开始就创建远多于机器数的分区，并整个地迁移分区：一台新机器从其他每台那里各接过几个，而没有任何键会改变它所在的分区。"
        "<bookmark mark='c'/>迁移本身是一支小心翼翼的舞蹈。复制分区，把复制期间产生的写入以流的方式传过去，切换路由表，然后才删除旧的副本。",
    "Other access paths need secondary indexes, and those can be":
        "其他访问路径需要二级索引，而它们有两种分片方式。<bookmark mark='a'/>本地索引和数据放在一起：每个分片为自己的行建索引。写入留在一个分片上，但按任何其他字段的查询都必须询问每个分片，并等待最慢的那个。"
        "<bookmark mark='b'/>在第39部分的模型中，每台服务器每100次中有1次很慢。那么一个查询10个分片的请求，将近每10次就慢1次；查询100个分片的，将近每3次慢2次。"
        "<bookmark mark='c'/>全局索引按被索引的值本身来分片，所以查询只需询问一个索引分片。<bookmark mark='d'/>现在一次写入要涉及两个分片，而索引通常是异步更新的。"
        "DynamoDB 的全局二级索引是最终一致的。",
    "Some queries span shards anyway. <bookmark mark='a'/> Choose":
        "有些查询无论如何都要跨分片。<bookmark mark='a'/>选择分片键，让常见的查询不跨分片：按客户分片，把每个客户的用户、订单和发票放在一起，这样它们的连接就留在一台机器上。"
        "<bookmark mark='b'/>一个必须修改两个分片的事务，需要第39部分的两阶段提交。每个分片投赞成票，并锁住它的行。<bookmark mark='c'/>在第39部分的运行中，协调者在决定提交之后立刻崩溃，"
        "每个参与者都把锁持有了31秒，直到协调者恢复。<bookmark mark='d'/>所以要设计成每个操作只涉及一个分片，并把跨分片的路径当作罕见、缓慢、需要小心看守的例外。",
    # ------------------------------------------------------------------ s10_replication
    "Chapter nine. Replication in practice.":
        "第九章：实践中的复制。",
    "Part 39 gave the theory of replication; here is how it is":
        "第39部分给出了复制的理论；这里讲它在日常中是怎样使用的。<bookmark mark='a'/>大多数系统从一个领导者开始，它接收每一次写入，并把它追加到一个日志里。"
        "<bookmark mark='b'/>追随者重放这个日志。读通常占流量的大头，分散到各个追随者上，所以每个新的追随者都增加读容量，而且还是一个热备。<bookmark mark='c'/>麻烦在于，传送日志需要时间。"
        "追随者的副本稍稍落后：通常落后几毫秒，过载时则落后得多。",
    "That lag breaks a promise users take for granted: to see":
        "这种滞后打破了一个用户视为理所当然的承诺：看到自己刚写的东西。<bookmark mark='a'/>在第39部分的模拟中，追随者平均在领导者之后100毫秒应用每次写入，而用户的下一次读会去3个副本中的任意一个。"
        "<bookmark mark='b'/>立刻就读，每3次读有2次看不到这次写入。100毫秒之后，大约4次中有1次；半秒之后，200次中有1次。<bookmark mark='c'/>常见的修正有两种。"
        "在用户写入之后的一小段时间里，把这个用户的读发给领导者。<bookmark mark='d'/>或者让写入返回它在日志中的位置，只从已经到达那个位置的副本上读。",
    "When the leader dies, a follower must take over, and the":
        "领导者死掉时，必须由一个追随者接管，而第一个问题是知道它死了。<bookmark mark='a'/>追随者期待心跳，这里是每100毫秒一次，超时之后就怀疑领导者出了问题。第39部分在一个抖动的网络上测量了这种权衡。"
        "150毫秒的超时大约十分之一秒就能察觉一次崩溃，但每小时引发250次误报；300毫秒，大约3次；3秒，一次都没有。<bookmark mark='b'/>然后，数据最新的追随者被提升，客户端被重定向。"
        "<bookmark mark='c'/>在异步复制下，旧领导者已经确认、却从未传送出去的写入，就这样消失了。<bookmark mark='d'/>半同步复制等待一个追随者确认每次写入，不会丢失任何已确认的东西，"
        "代价是一次往返。",
    "The dangerous failure is a leader that is not dead, only":
        "危险的故障是一个没有死、只是暂停了的领导者。<bookmark mark='a'/>领导者 A 持有一份编号为33的租约，并在它之下写入。然后它停顿了，也许是一次漫长的垃圾回收，它的租约就到期了。"
        "<bookmark mark='b'/>锁服务把一份编号为34的新租约授予 B，B 开始写入。<bookmark mark='c'/>然后 A 醒来，仍然相信自己是领导者，也去写：两个领导者，也就是脑裂。"
        "<bookmark mark='d'/>第38部分的隔离令牌能阻止它。每次写入都带着它的租约编号，而存储记住它见过的最大编号，所以在见过34之后就拒绝33。检查必须放在存储里：不能指望一个暂停过的领导者检查它自己的时钟。",
    "Finally, leaders in several regions, each accepting writes":
        "最后，是在几个区域各有一个领导者，各自在本地接受写入：双活（active-active）。写入在任何地方都很快，但两个区域可能在得知对方之前就修改了同一条记录。<bookmark mark='a'/>第39部分模拟过它："
        "两个区域，相隔50毫秒，各自每秒写同一个键5次。全部写入中有五分之一与另一个区域的某次写入是并发的。<bookmark mark='b'/>最后写入者胜保留较大的时间戳，并悄悄丢掉另一个：即使时钟完美，"
        "也有将近百分之10的写入丢失。<bookmark mark='c'/>如果一个时钟快了100毫秒，它还会丢掉那些已经看到了被保留者的写入：大约百分之16丢失；快了四分之一秒时，百分之23。"
        "<bookmark mark='d'/>版本向量什么都不丢。它们把两个版本都交回来，由一条规则来合并，或者由一个 CRDT 来合并。",
    # ------------------------------------------------------------------ s11_ids
    "Chapter ten. Unique IDs.":
        "第十章：唯一 ID。",
    "Every record needs a name, and with many machines the":
        "每条记录都需要一个名字，而有了许多台机器，显而易见的答案就不管用了。<bookmark mark='a'/>单个数据库计数器依次发出1、2、3。但这样一来，系统中的每次插入都要询问同一台机器：一个瓶颈，也是一个单点故障。"
        "<bookmark mark='b'/>拆分计数器有帮助。2010年，Flickr 运行了两台票号服务器，一台发奇数，另一台发偶数。<bookmark mark='c'/>另一个答案是让每台机器自己铸造名字，"
        "选得让它们永不冲突，而不必询问任何人。",
    "The simplest way to need no one is to choose at random.":
        "最简单的不依赖任何人的办法，是随机地选。<bookmark mark='a'/>一个版本4的 UUID 有128位，其中6位固定，用来标记版本和变体，剩下122位是随机的。"
        "<bookmark mark='b'/>第17部分的生日界给出了 n 个这样的 ID 中有任意两个发生冲突的概率：大约是1减 e 的负指数次方，指数是 n 的平方除以2的123次方。"
        "<bookmark mark='c'/>10亿个 ID：大约是10的19次方分之一的机会。1万亿个：10的13次方分之一。即使到了1000万亿个，也只有大约千万分之一。只有接近270亿亿个时，概率才是一半对一半。"
        "<bookmark mark='d'/>实践中，一个坏掉的随机数生成器远比运气不好更有可能。",
    "Random IDs scatter; often we want them to sort by time.":
        "随机的 ID 是分散的；我们常常希望它们按时间排序。<bookmark mark='a'/>Twitter 的 Snowflake 始于2010年，它打包64位：41位是从一个选定纪元起算的毫秒数，10位标识机器，"
        "12位在同一毫秒之内计数。<bookmark mark='b'/>这是来自7号机器的3个 ID：两个在同一毫秒内，序列号往上数；一个在下一毫秒，时间字段走了一格，序列号从0重新开始。"
        "<bookmark mark='c'/>41位的毫秒数可以用大约70年，每台机器每毫秒能铸造4096个 ID，除了分配机器编号之外，不需要任何协调。<bookmark mark='d'/>UUID 版本7，"
        "2024年在 RFC 9562 中标准化，用128位做同样的事：先是48位的 Unix 毫秒数，然后是74个随机位。它们按创建时间排序，不需要机器编号。",
    "Time-ordered IDs inherit the troubles of Part 38's clocks.":
        "按时间排序的 ID 继承了第38部分时钟的种种麻烦。<bookmark mark='a'/>假设时间守护进程把一台机器的时钟往回拨了5毫秒。<bookmark mark='b'/>生成器看到一个它已经用过的毫秒，"
        "把序列号重置为0，于是铸造出一个它以前铸造过的 ID。<bookmark mark='c'/>修正办法是记住发出过的最后一个时间戳，永远不低于它：在那一毫秒之内继续计数，序列号用完时就等待。"
        "<bookmark mark='d'/>在机器之间，时钟也不一致，所以来自不同机器的 ID 只能在它们之间的偏斜范围内有序。可以按它们排序和分页，但绝不要用它们来判定两次写入中哪一次先发生。",
    "Ordered IDs pay off in the index, Part 17's B-tree.":
        "有序的 ID 在索引上得到回报，也就是第17部分的 B 树。<bookmark mark='a'/>把20万个键插入一棵 B+ 树的叶子层，每页100个键。随机的键落得满树都是，把页一分为二，使它们只有百分之69满："
        "2889个页。<bookmark mark='b'/>按时间排序的键只碰最右边的页，所以每个页都被完全填满：2000个页。<bookmark mark='c'/>更大的差别在工作集。最后1万次随机插入碰到了2730个页，"
        "它们全都必须留在内存里；有序插入只碰到了101个。<bookmark mark='d'/>代价是：最右边的页，或者第八章的最后一个范围分片，成了热点，而且每个 ID 都暴露了它是何时生成的。",
    # ------------------------------------------------------------------ s12_blobs
    "Chapter eleven. Blobs and the edge.":
        "第十一章：大对象与边缘。",
    "The Job takes books, and books are blobs: big, opaque,":
        "那项任务接收书，而书是大对象（blob）：体积大、不透明、写一次、读许多次。<bookmark mark='a'/>如果放在数据库的行里，它们会跟着进入每一份备份、每一个副本和每一个缓存。"
        "<bookmark mark='b'/>所以数据库只保存描述这本书的一小行：它的哈希值，以及一个键。<bookmark mark='c'/>字节进入对象存储，一个从键到不可变对象的扁平映射，通过 HTTP 整体地读写："
        "从2006年起的 Amazon S3，以及它的模仿者们。<bookmark mark='d'/>现在两个系统必须保持一致，所以先写字节，再写行。行永远不会指向空无；最坏的情况下，一个大对象成了孤儿，由一个清扫程序删掉它。",
    "An object store's whole promise is that bytes are not lost.":
        "对象存储的全部承诺，就是字节不会丢失。<bookmark mark='a'/>三份完整的副本能扛过两块磁盘故障，代价是三倍的空间。<bookmark mark='b'/>纠删码做得更好。把对象切成10个片段，"
        "再用 Reed-Solomon 码算出另外4个，这样14个中的任意10个都能重建它。<bookmark mark='c'/>丢掉任意4块磁盘，什么都不会丢失。<bookmark mark='d'/>第45部分的模型，"
        "假设每年有百分之2的磁盘故障、修复需要一天，给出了一年内丢失一个对象的概率。三份副本：大约百亿分之4。10加4：大约百万亿分之4.5，而占用的空间不到一半。",
    "Big files travel in pieces. <bookmark mark='a'/> A multipart":
        "大文件分块传输。<bookmark mark='a'/>分段上传并行地发送各块，只重试失败的那一块，最后再把它们拼接起来。<bookmark mark='b'/>用每一块字节的哈希来给它命名，"
        "就像第41部分的 git 给每个对象命名那样：相同的块只存一次，每次下载都能被校验。<bookmark mark='c'/>但切口放在哪里？每6个字节切一刀，那么在开头插入一个字节，就会让每个边界都移位：每一块都变了。"
        "<bookmark mark='d'/>基于内容的分块，在最后几十个字节的滚动哈希匹配某个模式的地方下刀，就像2001年的低带宽文件系统那样。现在一次插入只改变它落进的那一块。",
    "Who carries the bytes? Not the application servers, if we":
        "由谁来搬运这些字节？如果能避免，就不要让应用服务器来。<bookmark mark='a'/>客户端向 API 请求上传的许可。API 持有一把密钥，返回一个 URL，其中写明对象和一个过期时间，并用一种带密钥的哈希，"
        "即 HMAC，对恰好这两者签名。<bookmark mark='b'/>客户端把字节直接发给存储，存储共享这把密钥，并检查签名。改动对象或过期时间，检查就会失败；过期之后，请求会被拒绝。"
        "<bookmark mark='c'/>下载也是同样的方式。但这个链接是一种能力凭证：谁持有它，谁就能使用它，所以要让过期时间短一些。",
    "Downloads go through the content delivery network of Parts":
        "下载经过第42和45部分的内容分发网络，而边缘缓存的好坏取决于它的键。<bookmark mark='a'/>默认情况下，键是整个 URL。加上一个跟踪参数或一个签名，对同一本书的3个请求就成了3个键，"
        "在源站产生3次未命中。<bookmark mark='b'/>所以要规范化这个键：去掉不改变字节的参数，在边缘检查签名，但不把它放进键里。1次未命中，2次命中。"
        "<bookmark mark='c'/>Vary 头把请求头加进键里：按编码，几个版本；按用户代理，几千个。<bookmark mark='d'/>更好的办法是把内容的哈希放进 URL。这些字节永远不会变，"
        "所以边缘可以把它们保存一年，而一个新版本就是一个新名字。",
    # ------------------------------------------------------------------ s13_geo
    "Chapter twelve. Maps as keys.":
        "第十二章：把地图变成键。",
    "A map query is a box in two dimensions: every café within a":
        "一次地图查询是二维中的一个方框：一公里以内的每一家咖啡馆。<bookmark mark='a'/>但第35部分的 B 树只能给单个数字排序。<bookmark mark='b'/>只给经度建索引，"
        "这个方框会返回一整条带子：第22部分的60个点中的23个。只用纬度，返回22个。<bookmark mark='c'/>而方框里只有8个。<bookmark mark='d'/>我们想给每个地方一个键，"
        "让彼此靠近的地方得到彼此靠近的键。那样一个普通的索引就够了。",
    "The oldest answer interleaves the bits. <bookmark mark='a'/>":
        "最古老的答案是把位交错起来。<bookmark mark='a'/>取 x 为5、y 为3的格子，把两者都写成二进制，轮流取 y 的一位，再取 x 的一位：得到27。"
        "<bookmark mark='b'/>用这种方式给每个格子编号，键就在每个尺度上都描出一个 Z 字，正如 Guy Morton 1966年在 IBM 描述的那样。"
        "<bookmark mark='c'/>每对位选出一个象限，所以地图上的一个正方形就是一段键的范围。<bookmark mark='d'/>缺陷在于跳跃：格子15和37是紧挨着的。",
    "Geohash, published by Gustavo Niemeyer in 2008, is the":
        "Geohash 由 Gustavo Niemeyer 在2008年发布，它就是地球上的 Z 序。<bookmark mark='a'/>轮流把经度、纬度对半分，每5位拼写成32个字符中的一个："
        "第一个字符指明这32个格子中的一个。<bookmark mark='b'/>每多一个字符，格子就再分成32份：7个字符能把伦敦市中心定位到大约95米乘153米。"
        "<bookmark mark='c'/>纽约与伦敦没有共同的前缀。<bookmark mark='d'/>但伦敦正好在格子 g 的边上；在格林尼治子午线以东，地址以 u 开头。所以一次搜索要覆盖这个格子和它的8个邻居。",
    "David Hilbert's curve of 1891 removes the jumps. <bookmark":
        "希尔伯特（David Hilbert）1891年的曲线消除了跳跃。<bookmark mark='a'/>它访问同样的象限，但会旋转各个部分，让每一步都走到隔壁。"
        "<bookmark mark='b'/>查询这个由12个格子组成的方框。沿着 Z 序，它落进7段键，即7次范围扫描；沿着希尔伯特曲线，只有4段。<bookmark mark='c'/>在一个256乘256的网格上，"
        "一个16乘16的方框在 Z 序上大约需要30个范围，在希尔伯特曲线上需要15个。有些邻居在两种曲线上仍然相隔很远：每条曲线都必须在某个地方断开。"
        "<bookmark mark='d'/>Google 的 S2 把地球投影到一个立方体上，沿一条希尔伯特曲线给每个面排序，并用64位整数给格子命名，共30层深。",
    "Geohash and S2 cut the map the same way everywhere.":
        "Geohash 和 S2 在任何地方都用同样的方式切割地图。<bookmark mark='a'/>四叉树只在必要的地方切：凡是容纳超过3个点的正方形就拆分，并重复下去，所以格子在城市里小，在海面上大。"
        "<bookmark mark='b'/>正方形不便于描述移动：4个邻居共享一条边，另外4个只共享一个角，距离是1.41个边长。六边形的6个邻居全都一样远。"
        "<bookmark mark='c'/>Uber 的 H3 于2018年开源，用六边形在16种分辨率上铺满地球，每个格子大约是它父格子的七分之一。代价是：每种分辨率上都有12个五边形，"
        "而且子格子只能大致地铺满它们的父格子。",
    "The commonest map question is: what are the nearest three?":
        "最常见的地图问题是：最近的3个是什么？<bookmark mark='a'/>先在查询所在的格子里找，再在它周围一圈一圈地找，直到有3个候选。<bookmark mark='b'/>这还不是答案：经过第3个候选的那个圆，"
        "触及了尚未搜索的格子，那里可能藏着一个更近的点。把那些也搜一遍，再按精确距离排序。<bookmark mark='c'/>第22部分的 kd 树在2万个点中找到一个最近邻，只访问了它4万个节点中的大约25个。"
        "<bookmark mark='d'/>PostGIS 用它的 R 树索引回答这类查询，而第49部分的网约车派单系统则在六边形上提出这类问题。",
    # ------------------------------------------------------------------ s14_realtime
    "Chapter thirteen. Real-time blocks.":
        "第十三章：实时构件。",
    "Most of the web is a client asking and a server answering;":
        "网络的大部分是客户端发问、服务器作答；实时功能需要服务器先开口。<bookmark mark='a'/>最简单的办法是轮询：每10秒问一次。消息要等到下一次轮询，而大多数回答都是空的。"
        "<bookmark mark='b'/>长轮询，2006年被命名为 Comet，发出一个请求，服务器一直挂着它，直到有消息，然后客户端立刻再问：纯粹的 HTTP，每条消息一次往返。"
        "<bookmark mark='c'/>WebSocket 于2011年在 RFC 6455 中标准化，它以一个 HTTP 请求开始，然后升级为一条保持打开的双向连接；每条消息是一个只有几字节头部的帧。"
        "<bookmark mark='d'/>对于单向的流，服务器发送事件（Server-Sent Events）让一个 HTTP 响应一直保持打开。",
    "Open connections are state. <bookmark mark='a'/> Connection":
        "打开的连接就是状态。<bookmark mark='a'/>每台连接服务器都持有成千上万个套接字。要联系一个用户，先在注册表里查出他所在的服务器，再把消息转发过去。"
        "<bookmark mark='b'/>一台服务器死掉时，它的所有客户端会同时重新连接到其他服务器上。<bookmark mark='c'/>第43部分测量过这种形态：一项服务宕机10秒，客户端每秒重试一次，"
        "结果每秒涌来990个请求，而容量只有100，直到第119秒才恢复。用了指数退避和随机抖动，峰值是381，在第69秒恢复。<bookmark mark='d'/>所以客户端要带着抖动重新连接，服务器在停机之前要先排空。",
    "Notifications reach people who are not looking. <bookmark":
        "通知要送达那些没在看的人。<bookmark mark='a'/>一个事件进入通知服务，服务检查用户的偏好，施加第五章的限流，并盖上一个幂等键。一个队列为每个渠道供给一个工作进程：推送、电子邮件、短信。"
        "<bookmark mark='b'/>推送要经过 Apple 或 Google 的服务，因为一部手机只为它的所有应用保持一条连接。<bookmark mark='c'/>自行轮询的应用会不停地唤醒无线电。"
        "在第42部分的模型中，10个相隔20秒的请求花费大约130焦耳；同样的10个请求放在一起，16.5焦耳，少了将近8倍。<bookmark mark='d'/>投递是至少一次的，所以幂等键让手机能丢掉重复的消息。",
    "Presence, the green dot beside a name, is a failure":
        "在线状态，也就是名字旁边的那个绿点，是一个故障检测器。<bookmark mark='a'/>每次心跳都续期一个键，否则它就会过期；心跳停止时，键过期，用户就离线了。"
        "<bookmark mark='b'/>超时就是第39部分的那个权衡。心跳每十分之一秒一次、带着随机延迟时，一个大约100毫秒就能察觉崩溃的超时，每小时会引发几百次误报；一个不引发误报的超时，则需要3秒。"
        "Phi 累积检测器会适应它见过的延迟。<bookmark mark='c'/>而且每一次变化，对每个好友来说都是新消息，一种像第49部分信息流那样的扇出，所以许多应用只为屏幕上的人获取在线状态。",
    "The last block is Part 47's search. <bookmark mark='a'/> The":
        "最后一个构件是第47部分的搜索。<bookmark mark='a'/>数据库仍然是事实的来源。它的变更日志，来自第46部分，供给一个索引器，让搜索索引保持最新。应用程序把查询发给索引，拿回一些 id，"
        "再从数据库里取出记录。<bookmark mark='b'/>所以搜索是最终一致的：一个新条目在流水线的滞后之后才出现，而刚写了东西的用户应该从数据库里读它。"
        "<bookmark mark='c'/>输入提示在每次按键时都做搜索：输入 e、l、i、z，就返回我们30部小说中以它开头的5个最常见的词，Elizabeth 排第一。等输入出现停顿时再搜索，并缓存热门前缀。",
    # ------------------------------------------------------------------ s15_job
    "Chapter fourteen. The Job as a service.":
        "第十四章：作为服务的那项任务。",
    'f"The Job, one more time, now as a service: upload a':
        "那项任务，再来一次，这回作为一项服务：上传一本书，或者指定一本，得到它最常见的20个词。<bookmark mark='a'/>请求到达一个负载均衡器，它把请求分散到无状态的 API 服务器上。"
        "API 服务器先询问一个结果缓存；未命中时，它把工作放进一个队列，由{p['servers']}个工作进程中的一个从大对象存储取来这本书并计数。"
        "<bookmark mark='b'/>我们的模型有{p['books']:,}本书，有些远比其他的热门，一次计数平均需要{p['work_ms']:.0f}毫秒。<bookmark mark='c'/>餐巾纸算术说，"
        "如果工作进程从不空闲，它们每秒能处理{p['servers'] * 1000 / p['work_ms']:.0f}个请求。“从不空闲”正是问题所在。",
    'f"So we load-tested the design in simulation,':
        "于是我们在模拟中对这个设计做了负载测试，不断提高请求速率，并测量响应时间的中位数和第99百分位数。<bookmark mark='a'/>没有缓存时，中位数停在{p[0]['p50_ms']:.0f}毫秒附近，"
        "尾部在{p[0]['p99_ms']:.0f}毫秒附近，直到工作进程忙起来。每秒{last['qps']}个请求时，它们有百分之{100 * last['utilization']:.0f}的时间在忙，"
        "尾部已经增长到{last['p99_ms']:.0f}毫秒：又是第31部分的排队曲线。<bookmark mark='b'/>加上一个有300个条目的结果缓存。因为热度如此偏斜，"
        "百分之{100 * c[0]['hit_rate']:.0f}的请求命中它，在1毫秒内返回，所以中位数骤降，而工作进程只看到未命中的请求：同样的尾部现在能一直保持到大约每秒{c[-2]['qps']}个请求，"
        "是原来的两倍多。<bookmark mark='c'/>注意，中位数说明不了什么；尾部才告诉你拐点在哪里。",
    'f"Why did three hundred entries do so much?':
        "为什么300个条目作用这么大？<bookmark mark='a'/>第三章的公式回答了这个问题。对那项任务自己的目录，3000本书，热度服从齐普夫分布，"
        "Che 的公式预测300个条目能接住百分之{100 * che(3000, 300):.0f}，这正是服务测出来的数字。在第三章那个有10万个项的目录里，"
        "同样的300个条目用 LRU 只能接住百分之{100 * r['lru']:.0f}，如柱状图所示；像 TinyLFU 这样的准入过滤器能接住百分之{100 * r['tinylfu']:.0f}，"
        "接近可能的最好固定集合。<bookmark mark='b'/>命中率 h 把容量乘以1除以1减 h，只要询问缓存的代价很低，这就是为什么每个设计里都有缓存。<bookmark mark='c'/>代价是，"
        "一本书改变时答案可能是过时的，而一个热门条目过期可能引发一场击穿，这些是第四章的问题。",
    # ------------------------------------------------------------------ s16_frontier
    "Chapter fifteen, the frontier. Can a design be predicted,":
        "第十五章：前沿。一个设计能不能被预测出来，而不只是靠论证？",
    'f"An index maps a key to a position. A B-tree does':
        "索引把一个键映射到一个位置。B 树用一个由有序页组成的层级来做这件事，对键本身一无所知。<bookmark mark='a'/>但从键到位置的映射是一个函数，而函数是可以学习的。用几条直线去拟合它，"
        "每条都保证预测的位置误差在一个固定范围之内，最后再做一次短的二分查找。<bookmark mark='b'/>在100万个突发的时间戳上，误差界为32时需要{L['rows'][1]['segments']}段，"
        "大约{L['rows'][1]['bytes'] / 1000:.0f}千字节，以及7次比较；B 树的内部节点占大约{L['btree_inner_bytes'] / 1000:.0f}千字节，"
        "要做大约{L['btree_steps']}次比较。<bookmark mark='c'/>Tim Kraska 和同事在2018年论证了学习型索引的价值；"
        "Paolo Ferragina 和 Giorgio Vinciguerra 的 PGM 索引加上了最坏情况下的保证。面向更新、多维和不断漂移的数据的学习型结构，仍然是未解决的问题。",
    "Design reviews are still mostly arguments. Three tools try":
        "设计评审大多仍然是争论。有三种工具试图把它们变成预测。<bookmark mark='a'/>排队网络，也就是把第31部分的数学推广到许多相连的队列，只凭服务时间就能预测吞吐量和等待时间，对理想化的系统是精确的。"
        "<bookmark mark='b'/>模拟，就像这一部分的负载测试，可以包含任何细节，但只覆盖有人想到要模拟的那些场景。<bookmark mark='c'/>而在轨迹上训练出来的学习型模型，能预测延迟并调优配置，"
        "在它们的数据之内很准确，在数据之外就不可靠。<bookmark mark='d'/>对一个尚不存在的系统，预测它的尾部而不只是平均值，并给出误差的界，这是一个未解决的问题。",
    "Some failures sustain themselves. <bookmark mark='a'/> A":
        "有些故障会自我维持。<bookmark mark='a'/>一个系统稳定地运行，随着负载上升，它在没有任何人察觉的情况下变得脆弱。<bookmark mark='b'/>然后一个触发因素，一次短暂的网络抖动，"
        "或者一个重启后变冷的缓存，把它推进过载。<bookmark mark='c'/>触发因素结束了，但过载没有：超时引起重试，重试引起更多超时，未命中让缓存一直是冷的。"
        "Nathan Bronson 和同事在2021年把这些称为亚稳态故障；第43部分的重试风暴就是其中之一。<bookmark mark='d'/>在触发之前检测出脆弱性，以及证明一个设计没有糟糕的稳定状态，"
        "都是未解决的问题。",
    "Open problems. <bookmark mark='a'/> Learned indexes that":
        "未解决的问题。<bookmark mark='a'/>在数据被插入、删除和漂移时仍能保持其保证的学习型索引。<bookmark mark='b'/>在一个设计被建造出来之前，预测它的尾部延迟，并给出误差的界。"
        "<bookmark mark='c'/>检测出亚稳态故障之前的那些脆弱状态。<bookmark mark='d'/>还有在不断变化的真实流量上，准入和淘汰都接近最优的缓存。"
        "<bookmark mark='e'/>这一部分的研究题要求：当热度服从齐普夫定律但随时间漂移时，给出一个缓存准入策略，它相对于最好的固定项集合具有可证明的竞争比。",
    # ------------------------------------------------------------------ s17_outro
    "What we built in this part. A napkin that turns daily users":
        "这一部分我们构建了什么。一张把日活跃用户变成每秒查询数、太字节和带宽的餐巾纸。用两个随机选择和 Maglev 的表做负载均衡，后者在一台服务器离开时几乎什么都不用移动。命中率可由 Che 的公式预测的缓存，"
        "以及一个胜过 LRU 的准入过滤器。缓存击穿，以及消除它的概率性提前刷新。令牌桶，以及为什么固定窗口会放过两倍于上限的请求。按时间排序的标识符，以及为什么随机的键会把 B 树打散。把地图变成键的曲线。"
        "还有作为服务的那项任务，一个小小的缓存就让它在尾部约束下的容量翻了一倍多。一个思想贯穿其中：先估算，再让数字来挑选构件。",
    "Where this comes back. Part 49 designs eight whole systems,":
        "这些内容会在哪里再出现。第49部分用这些构件设计8个完整的系统，从短网址服务到网约车服务。第50部分让它们持续运行，靠的是服务级目标和容量规划。第56部分通过图的谱来研究负载与扩张，第59部分研究底层分布式算法的理论，"
        "第60部分研究那些不断改变餐巾纸上数字的硬件。",
    "In practice. Estimate the peak queries per second, the":
        "实践中。在画第一个方框之前，先估算高峰时的每秒查询数、多年的存储量和带宽，误差在几倍以内。用两个随机选择中负载较轻的那个来均衡，在需要亲和性的地方使用一致性哈希。测量缓存的命中率，给过期时间加上抖动，合并相同的请求，"
        "并提前刷新热门条目。在边缘放置令牌桶，用滑动窗口而不是固定窗口。还有，为 B 树选择按时间排序的标识符，并选择能把热数据分散开的分片键。",
    "Six problems, with full solutions in the part's notes. Pause":
        "六道习题，完整解答在这一部分的笔记里。可以在任何一道上暂停。第五道是构建题：给那项任务的服务加上请求合并，让每个缺失的键只被重建一次，并在缓存被清空时测量尾部。最后一道标有星号，是研究题：一个准入策略，"
        "并证明当热度漂移时，它离最好的缓存有多近。",
    "Next time, Part 49: system design case studies. Eight":
        "下一次，第49部分：系统设计案例研究。8个人人都在用的系统，短网址服务、信息流、聊天服务、视频平台、网约车派单系统等等，每一个都用这一部分的构件从餐巾纸开始设计，并在模拟中做压力测试。",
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
