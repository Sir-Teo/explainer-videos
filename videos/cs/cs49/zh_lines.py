"""Chinese narration for cs49: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第49部分：系统设计（二）：案例研究"

CHAPTERS = {
    "Hook": "8个人人都在用的系统",
    "Shortener": "1. 短网址服务",
    "Feed": "2. 信息流：扇出",
    "Timeline": "3. 信息流：排序与读取",
    "Chat": "4. 聊天服务",
    "Crawler": "5. 网络爬虫",
    "Dispatch": "6. 网约车派单",
    "Video": "7. 视频平台",
    "Payments": "8. 支付账本",
    "Collab": "9. 协同编辑器",
    "Kv": "10. Dynamo 式键值存储",
    "Metrics": "11. 指标流水线",
    "Job": "12. 每天100万本书的那项任务",
    "Frontier": "13. 前沿：设计如何失败，哪些仍属未知",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Someone with a hundred million followers posts one photo.":
        "一个有一亿粉丝的人发了一张照片。<bookmark mark='a'/>你可以马上把它复制到一亿个动态里。为一张照片，这活儿可不少。<bookmark mark='b'/>或者什么都不做，等每个人打开应用时再去找。那样每个人都得等。<bookmark mark='c'/>你会选哪个？这样的问题藏在你每天用的应用背后：短链接、打车、视频、绝不能丢的消息。<bookmark mark='d'/>每一个看起来都简单，每一个都有一处真正难的地方。这部片子要把那个地方找出来，一共八次。",
    # ------------------------------------------------------------------ s01_hook
    "Tap a short link. One address, out of billions, has to":
        "点一下短链接。几十亿个地址中的那一个，必须在你察觉到等待之前返回。<bookmark mark='a'/>这一部分设计8个这样的系统，也就是几乎人人都在用的那种。短网址服务、信息流、聊天服务和网络爬虫。<bookmark mark='b'/>网约车派单系统、视频平台、支付账本和协同编辑器。"
        "<bookmark mark='c'/>每一个都取决于一个困难的思想，而每一个这样的思想，这个系列都已经构建过：生日界、扇出、逻辑时钟、布隆过滤器、指派问题、控制回路、幂等性和 CRDT。"
        "每个设计都从一张餐巾纸开始，在一次模拟中结束。",
    "Every case follows the method of Part 48. <bookmark":
        "每个案例都遵循第48部分的方法。<bookmark mark='a'/>需求在先：系统必须做什么，以及做得多好，用数字来表达。<bookmark mark='b'/>然后是餐巾纸："
        "高峰时的每秒查询数、存储量和带宽。然后是接口和数据模型，也就是调用和键。<bookmark mark='c'/>然后是用各个构件搭成的高层设计，并追踪一个请求穿过它的全过程。"
        "<bookmark mark='d'/>然后是难点，也就是设计可能失败的那一处，用数字来检验。最后是它被迫做出的权衡，因为从来没有不带权衡的设计。",
    "This is Part 49 of Computer Science, Built. <bookmark":
        "这是计算机科学，从零搭建，第49部分。<bookmark mark='a'/>我们会为短网址服务的标识符确定长度，并在一张幂律图上为信息流选择扇出方式；给聊天的消息排序；"
        "让爬虫保持礼貌；把乘客与司机的匹配当作指派问题来解；把视频码率的自适应当作一个控制回路；维护一个总和永远为零的账本；让两个编辑器收敛；组装一个 Dynamo 式的存储；"
        "最后以每天100万本书的规模运行那项任务。",
    # ------------------------------------------------------------------ s02_shortener
    "Chapter one. A URL shortener.":
        "第一章：短网址服务。",
    'f"A URL shortener has two calls. <bookmark mark=':
        "短网址服务有两个调用。<bookmark mark='a'/>一个把长地址变成短码；另一个从短码重定向到地址。链接必须保存许多年，重定向必须很快。<bookmark mark='b'/>在餐巾纸上，"
        "假设每月有1亿个新链接：大约每秒{w:.0f}个。<bookmark mark='c'/>如果每个链接被点击100次，那就是大约每秒{r:,.0f}次重定向，高峰时是它的3倍："
        "读远远多于写。<bookmark mark='d'/>5年就是60亿个链接，每个500字节，就是3太字节，这还没算复制。",
    "How short can the code be? <bookmark mark='a'/> Letters in":
        "短码能有多短？<bookmark mark='a'/>大小写字母加上数字，一共62个符号，所以 N 个链接需要的字符数，是以62为底的 N 的对数，向上取整。<bookmark mark='b'/>100万个链接用4个字"
        "符就够了，10亿个用6个，1万亿个用7个。<bookmark mark='c'/>转换一个数，就是第4部分的位置记数法：反复除以62，余数从下往上读，就是第1万亿个链接的各位数字。"
        "<bookmark mark='d'/>我们的60亿个链接只需要6个字符。长度从来不是问题。为每个链接选出它的编号才是。",
    "The design uses Part 48's blocks. <bookmark mark='a'/> A":
        "这个设计使用第48部分的构件。<bookmark mark='a'/>一次点击到达一个负载均衡器，它用 Maglev 哈希把请求分散到无状态的应用服务器上。它们后面是一个缓存，"
        "以及一个把短码映射到地址的键值存储，也就是第十章的 Dynamo 式存储。<bookmark mark='b'/>跟着一次读走一遍。应用服务器询问缓存，热门的短码几乎总在那里，"
        "然后用一个重定向作答；一条点击记录被放进一个日志，也就是第46部分的流，那里有一个作业按链接统计点击数。<bookmark mark='c'/>写要少见得多。应用服务器从协调者分给它的一个100万编号的号段里取出下一个编"
        "号，保存短码和地址，然后返回短码。",
    'f"There are three ways to choose the number.':
        "选择编号有三种办法。<bookmark mark='a'/>第一种对地址做哈希，保留 k 个字符。根据第17部分的生日界，远在空间被填满之前就会发生冲突：用6个字符时，"
        "100万个链接中大约有9次冲突，1亿个链接中有88000次。所以每次写都必须检查存储，遇到冲突就重试。<bookmark mark='b'/>第二种是计数器，按号段分发："
        "不用检查，短码最短，但连续的短码可以被猜到。<bookmark mark='c'/>第三种是第48部分的 Snowflake 标识符：完全不需要协调，但它的64位要占{sf_chars}个字符。"
        "<bookmark mark='d'/>常见的选择是计数器，在短码不能被猜到时，再让它经过一个固定的置乱双射。",
    'f"The redirect itself is a choice, from Part 42':
        "重定向本身也是一个选择，来自第42部分的 HTTP 缓存。<bookmark mark='a'/>301 表示这次搬迁是永久的。浏览器和边缘缓存会记住它，第二次点击根本到不了我们这里："
        "很便宜，但我们失去了分析数据，也再也无法让这个链接改指别处。<bookmark mark='b'/>302 表示临时，所以每次点击都会回来，并被计数。<bookmark mark='c'/>齐普夫定律让这一点负担得起："
        "少数链接获得了大部分点击。在第48部分的齐普夫流量上，一个容纳百分之1的项的缓存能接住百分之{vals[2]:.0f}的请求，容纳百分之10的能接住百分之{vals[4]:.0f}。"
        "<bookmark mark='d'/>权衡在于我们服务器的负载，与我们保留的数据和控制权之间；一个缓存存活时间很短的 301 介于两者之间。",
    # ------------------------------------------------------------------ s03_feed
    "Chapter two. A news feed, and the question of fan-out.":
        "第二章：信息流，以及扇出的问题。",
    'f"A news feed shows each user the recent posts of':
        "信息流向每个用户展示他所关注的每个人最近的帖子。<bookmark mark='a'/>数据是一张关注者图，而真实的关注者图服从幂律：大多数账号只有几十个关注者，"
        "而少数几个有数百万。<bookmark mark='b'/>我们的工具从这样一条定律中抽出一张有{f['users']:,.0f}个用户的合成图。中位数账号有{f['median_followers']:.0f}个关注者"
        "，但平均值是{f['mean_followers']:.0f}，被那些巨头拉高了，而最大的账号被所有人关注。<bookmark mark='c'/>每个用户每天发半条帖子，"
        "打开时间线20次：5万条帖子，对上200万次读取。问题是，什么时候去做把这些帖子汇集到一起的工作。",
    'f"There are two ways. <bookmark mark=':
        "有两种办法。<bookmark mark='a'/>写时扇出，也就是推：有人发帖时，把帖子写进每个关注者的时间线，这样读一条时间线就是一次读取。<bookmark mark='b'/>读时扇出，"
        "也就是拉：每条帖子连同作者只存一次，每次读取时，再把读者关注的每个人最近的帖子收集起来。<bookmark mark='c'/>在我们的图上，推的代价是5万条帖子乘以{f['mean_followers']:.0f}个关"
        "注者，每天大约{f['push_writes'] / 1000000.0:.1f}百万次时间线写入。拉的代价是200万次读取乘以{f['mean_followers']:.0f}个关注对象，"
        "大约{f['pull_reads'] / 1000000.0:.0f}百万次读取。<bookmark mark='d'/>每一条关注关系都是一个关注者对一个被关注者，"
        "所以两个平均值相等，而比值就是读取次数除以发帖数：{ratio:.0f}倍。读远多于写，所以按总工作量算，推胜出。",
    'f"Push has a flaw, and it lives at the top of the':
        "推有一个缺陷，它就住在幂律的顶端。<bookmark mark='a'/>当最大的账号发帖时，系统必须写{f['max_followers']:,.0f}条时间线，"
        "对时间线存储是一阵突发的工作，而最后一个关注者要等到最后一次写入落地，才能看到这条帖子。<bookmark mark='b'/>在对数刻度上，差距一目了然：中位数的帖子扇出到"
        "{f['median_followers']:.0f}条时间线，平均是{f['mean_followers']:.0f}条，而最大的扇出到全部时间线。一条这样的帖子的代价，"
        "相当于{f['max_followers'] / f['median_followers']:,.0f}条普通帖子。<bookmark mark='c'/>而且巨头虽少，"
        "分量却重：至少有1万个关注者的{top['celebrities']}个账号，大约占用户的千分之一，获得了全部关注的百分之{100 * share:.0f}。真实的网络里有拥有几千万关注者的账号。",
    'f"The cure is a hybrid. <bookmark mark=':
        "解决办法是混合。<bookmark mark='a'/>普通账号的帖子用推，超过某个阈值的账号的帖子在读取时拉取，再合并进来。我们的工具为每个阈值统计两种工作。"
        "<bookmark mark='b'/>按操作次数算，纯推仍然最便宜：拉取那{h['celebrities']}个巨头，会让总量变成大约{ops[1] / ops[0]:.0f}倍，"
        "因为每次读取都要拉。<bookmark mark='c'/>混合方案买到的是最坏情况。现在没有哪条帖子会扇出到超过{h['max_fanout_per_post']:,.0f}条时间线，"
        "而被拉取的帖子是人人都读的同样少数几个热门条目，缓存几乎可以免费地提供它们。<bookmark mark='d'/>Silberstein 和同事在2010年针对每一对用户做这个选择，"
        "比较作者发帖的频率与读者阅读的频率。权衡在于总工作量与尾部之间。",
    # ------------------------------------------------------------------ s04_timeline
    "Chapter three. A news feed, continued: ranking, and reading.":
        "第三章：信息流（续）：排序，以及读取。",
    'f"Chapter two decided how posts reach a timeline.':
        "第二章决定了帖子怎样到达一条时间线。现在来读一条。<bookmark mark='a'/>读者的请求到达一个无状态的时间线服务。<bookmark mark='b'/>它从缓存里取出读者的时间线，"
        "也就是由推送填充的一列帖子标识符，以及读者关注的少数几个巨头的最新帖子，这些是拉取来的。<bookmark mark='c'/>它把两个列表合并，最新的在前，然后补全（hydrate）它们："
        "在帖子存储里查出每个标识符，得到它的文本和作者。一个排序器给它们排序，然后返回一页20条。<bookmark mark='d'/>时间线保存的是标识符，而不是副本。"
        "Twitter 在2013年说过，每条时间线保存大约800个；对我们的10万个用户，每个8字节，那大约是{mem / 1000000.0:.0f}兆字节。而且删除一条帖子只是一次写入，"
        "而不是每个关注者一次。",
    "The newest post is rarely the one a reader most wants.":
        "最新的帖子很少是读者最想看的那一条。<bookmark mark='a'/>这里有6个候选，最新的在前，数字是编造的。<bookmark mark='b'/>Facebook 的 EdgeRank 在2010年公布，"
        "它把每一条的得分算成一个乘积：读者与作者的亲密度，帖子类型的权重，以及随时间的衰减。<bookmark mark='c'/>按得分排序，次序完全变了：排在最前面的不再是最新的帖子，"
        "一位好友16小时前的照片，排在一个陌生人1小时前的照片之前。<bookmark mark='d'/>现代的信息流用学习得到的模型取代了手工设计的乘积，这些模型预测读者可能采取的每一种行动，"
        "也就是第47部分的排序学习，分两个阶段：一个廉价的阶段挑选候选，一个昂贵的阶段给幸存者排序。",
    'f"A reader scrolls, and the app asks for the next':
        "读者往下滚动，应用请求下一页。<bookmark mark='a'/>这是一条时间线，最新的在前，以及第一页的4条。<bookmark mark='b'/>读者看着它的时候，"
        "顶部来了两条新帖子。<bookmark mark='c'/>如果下一页按偏移量请求，跳过4条再取4条，列表就已经移动了：读者会再次看到{len(dup)}条帖子，"
        "而数据库仍然要走过每一个被跳过的行，这是第43部分的问题。<bookmark mark='d'/>游标则说明上一页在哪里结束：比这条帖子更早的一切。它是数据中的一个位置，"
        "用一次索引查找就能找到，顶部的新帖子扰乱不了它。<bookmark mark='e'/>排序过的信息流在两页之间也会重新排序，所以它的游标指向排序列表的一个快照，"
        "在会话期间缓存起来，再加上快照中的一个位置。",
    "One more anomaly, from Part 39's replication. <bookmark":
        "还有一个异常，来自第39部分的复制。<bookmark mark='a'/>你发了一条帖子。写入去往领导者，副本稍后才追上。<bookmark mark='b'/>你立刻打开自己的时间线，"
        "这次读落在一个还没追上的副本上，你的帖子不在那里。于是你又发了一次。<bookmark mark='c'/>有三种解药。写入之后的一分钟里从领导者读。或者带上你最后一次写入的位置，"
        "让副本只有在应用到那个位置之后才作答，这是第39部分的会话保证之一。或者让应用自己显示你自己的帖子。<bookmark mark='d'/>只有写的人需要这个保证。"
        "其他人晚一秒看到帖子也无妨，信息流就能保持廉价。",
    # ------------------------------------------------------------------ s05_chat
    "Chapter four. A chat service.":
        "第四章：聊天服务。",
    'f"A chat service carries one-to-one and group':
        "聊天服务承载一对一消息和群组消息。<bookmark mark='a'/>每条消息都必须恰好到达一次，按顺序，到达每一台设备，包括那些关了机的手机，还要有回执和端到端加密。"
        "<bookmark mark='b'/>假设每天有1亿个用户，每人发40条消息：大约每秒{rate:,.0f}条，高峰时是它的3倍。<bookmark mark='c'/>消息体很小，"
        "每天大约{day * 100 / 1000000000.0:.0f}吉字节。<bookmark mark='d'/>不寻常的数字是连接数：一部等待中的手机保持着一条打开的连接，"
        "所以高峰时有5000万条连接是打开的。WhatsApp 在2012年报告过一台服务器上有200万条连接，所以原则上25台机器就能容纳它们；真实的机群要更大。",
    "Here is the design. <bookmark mark='a'/> Each phone keeps a":
        "这是设计。<bookmark mark='a'/>每部手机都向一个网关保持一条打开的 WebSocket：一条长期存在的连接，服务器可以在上面主动发送，不必等被问。"
        "网关只持有连接，别的什么都不做，所以它们可以数量众多而且简单。<bookmark mark='b'/>Ana 发送一条消息。她的网关把消息交给按对话分区的聊天服务，"
        "后者把它追加到这个对话的日志里。<bookmark mark='c'/>一个带短租约的会话注册表说明，Ben 的手机在3号网关上，于是消息顺着那条连接发下去。<bookmark mark='d'/>如果 Ben 的手机在"
        "休眠，推送服务就通过手机厂商的通知系统唤醒它，手机连上来，取回它错过的消息。",
    "The hard part is order. <bookmark mark='a'/> Ben asks,":
        "难点在于顺序。<bookmark mark='a'/>Ben 问：8点吃晚饭？Ana 读到了，回答：好。<bookmark mark='b'/>但她手机的时钟慢了3秒，"
        "所以她的回答被盖上的时间戳比他的问题还早。<bookmark mark='c'/>按手机的时钟排序，回答就排到了前面。服务器的时钟也各不相同，正如第38部分所展示的："
        "不同步的时钟无法可靠地给事件排序。<bookmark mark='d'/>修正办法是序列号。每个对话有一个所有者，也就是它所在分区的领导者，它在消息到达时给它们编号。"
        "Ana 是在看到41号之后回答的，所以她的回答得到一个更大的编号。这个顺序只在一个对话之内成立，而这正是读者看到的全部；一次重试的发送带着同一个客户端标识符，也就是第43部分的幂等键，"
        "并保留它的编号。",
    "Sequence numbers also give receipts and offline sync almost":
        "序列号还几乎免费地带来了回执和离线同步。<bookmark mark='a'/>每个对话的日志都是编了号的。Ben 的手机确认它已经收到的部分，直到44号：这就是第二个勾，"
        "已送达。<bookmark mark='b'/>Ben 看过之后，他的手机报告已读到42号。每个回执都是一条水位线，每个成员、每台设备一个数，而不是每条消息一条记录。"
        "<bookmark mark='c'/>现在 Ben 的手机关机了，又来了3条消息。<bookmark mark='d'/>它重新连接时，请求44号之后的所有消息，"
        "恰好得到它错过的那3条。而一部持有44号、却突然收到46号的手机，就知道45号丢了，并去请求它。",
    "Two last pieces. <bookmark mark='a'/> A group message is":
        "最后两部分。<bookmark mark='a'/>一条群组消息只存一次，然后扇出到每个成员，也就是第二章的推，而对非常大的群组则用拉。<bookmark mark='b'/>有了端到端加密，"
        "服务器只转发密文。在两台设备之间，Signal 的双棘轮算法，由 Trevor Perrin 和 Moxie Marlinspike 在2016年发布，通过对上一个链密钥求哈希来推导每条消息的密钥，"
        "这是第29部分的内容，并在用过之后删除它，所以一部被偷的手机读不了旧消息。<bookmark mark='c'/>每次回复还会混入一次新的 Diffie-Hellman 交换，"
        "这是第30部分的内容，它把窃贼挡在新消息之外。<bookmark mark='d'/>WhatsApp 的群组使用发送者密钥，两两分发一次，这样一条消息只加密一次。"
        "<bookmark mark='e'/>代价是：服务器无法搜索或过滤内容，而每多一台设备，就多一个接收者。",
    # ------------------------------------------------------------------ s06_crawler
    "Chapter five. A web crawler.":
        "第五章：网络爬虫。",
    "Requirements first. A search engine, like the one of Part":
        "需求在先。一个搜索引擎，就像第47部分的那个，希望每个月抓取10亿个网页，要有礼貌，并且同一个网页绝不抓两次。<bookmark mark='a'/>30天10亿个网页，"
        "大约是每秒386个网页。<bookmark mark='b'/>如果一次抓取需要半秒，同时大约有193个在进行中；每个网页100千字节，那大约是每秒三分之一吉比特，"
        "一台机器就能承担。<bookmark mark='c'/>让爬虫变难的是礼貌。一个有礼貌的爬虫，对任何一个主机每秒至多请求一个网页，所以为了保持它的速率，它必须同时忙于至少386个不同的主机。"
        "而且它必须记住它见过的每个 URL：10亿个。",
    "The design is a loop. <bookmark mark='a'/> Seed URLs enter":
        "这个设计是一个循环。<bookmark mark='a'/>种子 URL 进入待抓取队列（frontier），也就是仍待抓取的网页列表。抓取器取出一个，查找它的主机名并下载网页，"
        "解析器把它存起来。<bookmark mark='b'/>如果做得天真，名字查找会占主导，所以每个抓取器都保留一个 DNS 缓存，也就是第37部分的解析器；Mercator，"
        "Allan Heydon 和 Marc Najork 在1999年描述的那个爬虫，发现查找慢到值得自己写一个解析器。<bookmark mark='c'/>解析器还提取网页的链接。"
        "每个链接都与已见过的 URL 集合比对，只有新的才回到待抓取队列。<bookmark mark='d'/>在多台机器之间，工作按主机名的哈希来拆分，所以关于一个主机的一切都在一台机器上，"
        "而指向另一个主机的链接会被转发给拥有它的那台机器。",
    "The frontier is the heart of a crawler, and Mercator's":
        "待抓取队列是爬虫的心脏，而 Mercator 对它的设计至今仍是教科书式的。<bookmark mark='a'/>新的 URL 先按优先级，也就是按重要性或网页变化的频率，"
        "分进几个前端队列。<bookmark mark='b'/>它们后面是后端队列，每个主机一个，每个只放那个主机的 URL。<bookmark mark='c'/>一个堆，"
        "也就是第17部分的优先队列，以每个主机最早可以再次访问的时间为键，决定下一个抓取什么。弹出时间已到的主机，抓取它队列头部的 URL，再带着一个新时间把主机推回去。"
        "<bookmark mark='d'/>新时间就是礼貌规则：这里是每秒一个请求；一种常见的经验法则是等待上一次抓取所用时间的若干倍，这样一台吃力的服务器被请求的次数就会更少。",
    "And the crawler must not fetch a page twice. <bookmark":
        "而且爬虫不能把一个网页抓两次。<bookmark mark='a'/>已见集合是一个布隆过滤器，来自第20部分：每个 URL 设置几个位，由相互独立的哈希选出。"
        "<bookmark mark='b'/>一个新 URL，如果它的位全都已被设置，就被报告为见过，有时是错的：这3个位是被另外两个 URL 设置的。<bookmark mark='c'/>我们测量了自己的过滤器："
        "20万个 URL，每个9.6位，7个哈希，得到百分之1.005的假阳性，而公式给出的是百分之0.997。<bookmark mark='d'/>对10亿个 URL，"
        "那是1.2吉字节，放在内存里。一次假阳性的代价是一个网页永远不会被抓取；不存在假阴性，所以没有什么会被抓两次。<bookmark mark='e'/>不同的 URL 常常提供同样的文本，"
        "所以爬虫还会给内容算指纹。用 Moses Charikar 的 SimHash，相似的网页得到只相差几位的指纹，而 Google 的 Gurmeet Manku 和同事在2007年报告说，"
        "64位、至多3位不同，在80亿个网页上都行之有效。",
    # ------------------------------------------------------------------ s07_dispatch
    "Chapter six. Ride-hailing dispatch.":
        "第六章：网约车派单。",
    "A dispatcher must know where every driver is, all the time.":
        "派单系统必须时刻知道每个司机在哪里。<bookmark mark='a'/>假设有100万个司机在线，每部手机每4秒报告一次位置：那就是每秒25万次写入，每一次都替换上一次。"
        "<bookmark mark='b'/>所以热存储只保存每个司机的最新位置，放在内存里，按地图格子建索引，并让过时的条目过期；历史数据进入一个日志，就像第46部分那样。"
        "<bookmark mark='c'/>这些格子是六边形，就像第48部分里 Uber 的 H3 索引。一个六边形的6个邻居全都一样远，所以乘客附近的司机，就是乘客所在的格子以及它周围那一圈里的司机。",
    "Here is the whole service. <bookmark mark='a'/> Phones keep":
        "这是整个服务。<bookmark mark='a'/>手机向一个网关保持一条打开的连接，和第四章聊天服务用的是同一种连接服务器。<bookmark mark='b'/>在写路径上，"
        "司机上报的位置流经一个位置服务，它覆盖地理索引中每个司机的条目。<bookmark mark='c'/>在读路径上，乘客的请求到达派单服务，它向索引询问附近格子里的司机，"
        "按 ETA 服务给出的驾车时间给他们排序，然后通过被选中的司机已经打开的那条连接，向他发出一个派单邀约。如果司机拒绝了，或者几秒钟之内没有回应，邀约就转给下一个。",
    "The hard idea: which driver takes which rider? <bookmark":
        "难点在于：哪个司机接哪位乘客？<bookmark mark='a'/>显而易见的规则是贪心：每个请求到达时，就把最近的空闲司机给它。这里乘客 A 先到，拿走了 B 附近唯一的司机，"
        "于是 B 只能得到远处那个。<bookmark mark='b'/>把两个请求收集起来一起匹配，总距离就更小。匹配一批请求，就是第18部分的指派问题，可以精确求解；"
        "哈罗德·库恩（Harold Kuhn）1955年的匈牙利算法是第一个解法，而我们的求解器用一种更快的现代方法得到同样的最优解。<bookmark mark='c'/>我们做了模拟："
        "60位乘客和70个司机散布在一座10公里宽的城市里，重复200次。贪心的平均接驾距离是1.17公里；分批的是0.96公里。<bookmark mark='d'/>每一轮中最差的接驾距离下降得多得多，"
        "从4.8公里降到3.0公里，因为在贪心之下，最后的乘客只能拿到剩下的司机。代价是一个几秒钟的分批窗口。",
    "To choose among drivers, dispatch needs driving times,":
        "为了在司机之间做选择，派单需要驾车时间，每秒几千个。<bookmark mark='a'/>收缩层级（contraction hierarchies），由 Robert Geisberger 和同事在2008年提出，"
        "预先处理道路图。去掉最不重要的路口；凡是它的两个邻居之间的最短路径经过它的地方，就加一条同样长度的捷径。<bookmark mark='b'/>按重要性的顺序对每个路口重复这一步，"
        "图就获得了一个由捷径组成的层级。<bookmark mark='c'/>然后一次查询从两端运行迪杰斯特拉搜索，每一端都只往上爬，两者在顶部附近相遇。正如第18部分所测量的，"
        "这样一次查询确定的路口，只占普通迪杰斯特拉算法所确定的一小部分。",
    "The last piece is economic. <bookmark mark='a'/> In each":
        "最后一部分是经济上的。<bookmark mark='a'/>在每个格子里，每隔一两分钟，系统比较未完成的请求和空闲的司机。价格落在供给与需求相交的地方。<bookmark mark='b'/>一场音乐会结束时，"
        "需求猛增，而按原来的价格，司机不够。更高的价格让市场出清：它把司机吸引过来，并说服一些乘客等一等。<bookmark mark='c'/>Jonathan Hall、Cory Kendrick 和 Chris Nosko"
        " 在2015年比较了两个夜晚：一晚 Uber 的动态加价正常运作，另一晚它短暂失灵；没有它，完成的请求更少，等待更长。<bookmark mark='d'/>这里的权衡不是技术上的："
        "效率对公平，所以在紧急情况下，动态加价会被设上限。",
    # ------------------------------------------------------------------ s08_video
    "Chapter seven. A video platform.":
        "第七章：视频平台。",
    "A video platform must start quickly, never stall, and look":
        "视频平台必须启动得快，从不卡顿，并且在每个观众的网络连接允许的范围内尽可能好看。<bookmark mark='a'/>所以每个上传的视频都要编码好几次，形成一个质量阶梯，"
        "这里是6档，从每秒0.3兆比特到4.3兆比特，而每个版本都被切成2秒长的分段。<bookmark mark='b'/>一个清单文件把它们列出来：Apple 2009年的 HTTP Live Streaming 和2012"
        "年的 MPEG-DASH 标准都是这样工作的。每个分段都是一个通过 HTTP 获取的普通文件，所以第42部分的缓存提供视频，就像提供其他任何东西一样。<bookmark mark='c'/>播放器为每个分段选择一档；"
        "这里是我们基于缓冲区的播放器做出的选择。<bookmark mark='d'/>餐巾纸：最高一档的一小时视频，大约要发送1.9吉字节，而存储所有档位，每小时视频大约要花5吉字节。",
    "The design follows. <bookmark mark='a'/> An upload goes into":
        "设计随之而来。<bookmark mark='a'/>上传的视频进入一个队列，由编码器逐个处理。因为分段是彼此独立的，一部作品可以同时由许多台机器编码，这是第45部分那种按分钟租用的批处理作业。"
        "<bookmark mark='b'/>编码完成的分段放在一个大对象存储里，也就是源站，并通过第42部分的内容分发网络提供出去。<bookmark mark='c'/>热度服从齐普夫定律，"
        "正如第37部分在词语上发现的那样：少数作品占去了大部分观看，所以边缘保存头部，而对长尾中某个东西的请求，要一路回到源站。Netflix 走得更远：它的 Open Connect 缓存就放在互联网服务提供商自己的网络里，"
        "在夜间填入第二天可能被观看的内容。",
    "Choosing the rung is a control problem, the same shape as":
        "选择档位是一个控制问题，和第37部分的拥塞控制形状相同：行动，观察，调整。<bookmark mark='a'/>灰线是一条模拟连接的带宽，在好、中、差之间游移。"
        "显而易见的控制器是基于速率的：估计最近几次下载的吞吐量，选出低于它的最高一档。但估计有噪声，一次错误的猜测就会耗干缓冲区。<bookmark mark='b'/>Netflix 的 Te-Yuan Huang 和同事在"
        "2014年主张只根据缓冲区来选择：缓冲区低于储备区时用最低档，一旦超过缓冲垫就用最高档，两者之间是一条直线。这就是那个播放器：它的质量跟着它的缓冲区走。<bookmark mark='c'/>Xiaoqi Yin 和同事"
        "在2015年使用了模型预测控制：预测带宽，试遍在接下来5个分段上保持不变的每一种码率，选出使质量减去卡顿和切换惩罚之后最大的那一种，走出第一步，然后重新规划。",
    "We ran all three on five synthetic ten-minute traces.":
        "我们在5条合成的10分钟轨迹上运行了全部三种。<bookmark mark='a'/>平均质量：基于速率的是每秒2.33兆比特，基于缓冲区的是2.66，MPC 是2.79。"
        "<bookmark mark='b'/>卡顿：基于缓冲区的播放器一次都没有卡顿。基于速率的播放器卡顿了大约3秒，我们的 MPC 大约5秒：它靠信任自己的预测、少留储备，"
        "换来了最好的画面，于是突然的下降让它措手不及。Yin 和同事用了一个更好的预测器，发现 MPC 领先。<bookmark mark='c'/>三者切换质量的次数都在50到65次之间。"
        "<bookmark mark='d'/>哪一项最重要？Florin Dobrian 和同事在2011年发现，在他们研究的各种质量指标中，花在重新缓冲上的时间对观众参与度的伤害最大。"
        "画面与卡顿之间如何权衡，是一个产品决策，写进控制器的目标函数里。",
    # ------------------------------------------------------------------ s09_payments
    "Chapter eight. A payment ledger.":
        "第八章：支付账本。",
    "A payment system is first of all a ledger, kept the way":
        "支付系统首先是一个账本，按照会计师们500年来记账的方式来记。<bookmark mark='a'/>每笔支付都是一条有几行的日记账分录：50美元离开顾客，48.50美元到达商家，"
        "1.50美元作为手续费。这些行加起来等于零。金额是以分为单位的整数，绝不用浮点数，正如第4部分所警告的。<bookmark mark='b'/>第二笔支付，也一样。"
        "<bookmark mark='c'/>因为每条分录加起来都是零，整个账本也是，这是第2部分的归纳法：钱只被转移，从不被创造或丢失。<bookmark mark='d'/>分录只会被追加。"
        "错误靠一条把它冲销的新分录来修正，所以账本就是它自己的审计轨迹。",
    "The design. <bookmark mark='a'/> A client asks the payments":
        "设计。<bookmark mark='a'/>一个客户端请求支付 API 扣款50美元。API 把账本分录写进一个单领导者数据库，再由一个发件箱（outbox），"
        "也就是第43部分的模式，把请求送到银行卡处理方。<bookmark mark='b'/>然后回复丢了。客户端无法知道扣款是否发生了，所以它必须重试，而一个天真的服务器会扣两次款。"
        "<bookmark mark='c'/>解药是幂等键。客户端为每笔支付选一个键，并在每次尝试时都带上它。服务器在与账本分录相同的事务里记录这个键及其结果，所以一次重复的请求会找到这个键，"
        "返回存下的回复，而不是再扣一次款。<bookmark mark='d'/>Pat Helland 在2012年说得很简单：在一个充满重试的世界里，每个请求都应该是幂等的。",
    "We simulated it with our ledger instrument: five thousand":
        "我们用自己的账本工具做了模拟：5000笔随机金额的支付，其中有些尝试超时并被重试，有些被拒绝。<bookmark mark='a'/>没有键时，记入了6209条分录，"
        "有1390笔支付，将近十分之三，被扣了两次款。<bookmark mark='b'/>有了键，没有一笔支付被扣两次。<bookmark mark='c'/>现在看不变量。"
        "两个账本加起来都恰好是零。每一次重复扣款本身都是一条完全平衡的分录，所以账目是平的，却仍然是错的。<bookmark mark='d'/>平衡是一个不变量；每笔支付至多一条分录是另一个，"
        "而只有键表能强制保证它。",
    "A card payment is a state machine. <bookmark mark='a'/> It":
        "一笔银行卡支付是一个状态机。<bookmark mark='a'/>它被创建；发卡银行对它授权，冻结相应的额度；商家请款，钱开始流动；几天之后它完成结算，现金到账。"
        "一路上，它可能被拒绝，在请款之前被撤销，或者在请款之后被退款。<bookmark mark='b'/>状态转移只会向前，而且每一次都是对当前状态的一次比较并设置（compare-and-set），"
        "所以一次重复的请款会发现支付已经被请款，于是什么也不做。<bookmark mark='c'/>状态变化、它的账本行和发件箱消息，在第35部分的一个数据库事务里写入，"
        "所以永远不会只看到其中一个而看不到其他。",
    "Two more duties remain. <bookmark mark='a'/> The ledger is":
        "还剩两项职责。<bookmark mark='a'/>账本只是我们对事件的记录；处理方和银行各有各的记录。每天，我们的每条分录都要与处理方的结算文件逐一核对。大多数是一致的。"
        "<bookmark mark='b'/>有些不一致：金额不同，或者一方有、另一方没有的分录。这些进入一个队列，交给人来处理。<bookmark mark='c'/>最后一个权衡，"
        "是第39部分命名过的那个。在网络分区期间，账本宁可拒绝写入，也不让两个副本对一个余额产生分歧；它选择一致性而不是可用性。<bookmark mark='d'/>可用性在边缘赢回来："
        "接受请求，回答“处理中”，等账本可以写的时候，再让发件箱完成工作。",
    # ------------------------------------------------------------------ s10_collab
    "Chapter nine. A collaborative editor.":
        "第九章：协同编辑器。",
    "A collaborative editor lets several people type into one":
        "协同编辑器让几个人同时在一份文档里打字。<bookmark mark='a'/>每一次按键都必须立刻出现在打字者自己的屏幕上；没有人等待服务器。<bookmark mark='b'/>打字停下时，"
        "每一份副本都必须保存同样的文本：收敛。<bookmark mark='c'/>而且每次编辑都应该落在作者想要的位置，不管其他人在此期间输入了什么。<bookmark mark='d'/>这个设计很小。"
        "编辑器与一个协作服务器保持 WebSocket 连接，服务器转发每一个操作，并把它追加到一个日志里，日志再压缩成快照。<bookmark mark='e'/>负载很小，"
        "一份繁忙的文档也许每秒50个操作。难点在于顺序。",
    "Here is why order is hard. <bookmark mark='a'/> Two people":
        "这就是为什么顺序很难。<bookmark mark='a'/>两个人共享文本 the cat sat。<bookmark mark='b'/>在同一时刻，A 在位置1插入字母 z，"
        "B 在位置11，也就是末尾，追加一个 x。<bookmark mark='c'/>然后各自按原样应用对方的操作。在 B 那里，这仍然是对的。但在 A 那里，位置11不再表示末尾："
        "z 把一切都往右推了一位，所以 x 落在了 a 和 t 之间。<bookmark mark='d'/>两份副本，两种文本。一个位置只在它被创建时的那个状态里才有意义。",
    "Operational transformation, from Clarence Ellis and Simon":
        "操作转换，由 Clarence Ellis 和 Simon Gibbs 在1989年提出，在应用一个操作之前先修正它。<bookmark mark='a'/>A 把 B 在位置11的插入，"
        "针对它自己在位置1的并发插入做转换。那个插入在文本中更靠前，所以 B 的位置右移到12。<bookmark mark='b'/>现在两份副本一致了。<bookmark mark='c'/>规则很少："
        "在你之前的插入把你往右推，在你之前的删除把你往左拉，而平局由站点之间的固定优先级来裁决。<bookmark mark='d'/>在5000对随机的并发编辑上，转换每一次都收敛了；"
        "按原样应用，只有大约百分之6收敛。<bookmark mark='e'/>后来发现，在站点很多时，原来的算法会发散，所以1995年的 Jupiter，以及后来的 Google Docs，"
        "让每个操作都经过一台服务器，由它确定唯一的顺序。",
    "The other answer is to stop using positions. <bookmark":
        "另一种答案是不再使用位置。<bookmark mark='a'/>在一个序列 CRDT 里，这里是 Roh 和同事在2011年提出的可复制增长数组（RGA），每个字符都得到一个永久的名字："
        "一个计数器，加上创建它的那个副本。<bookmark mark='b'/>一次插入指明它跟在哪个字符后面。这里两个人同时在 t 后面打字。<bookmark mark='c'/>一条固定的规则来裁决："
        "名字较大的排在前面，在每个副本上、以任何到达顺序都是如此。被删除的字符作为墓碑留下来，这样后来的插入仍然可以指明它。<bookmark mark='d'/>在50次会话中，"
        "每次3个人做30次编辑，以一种尊重因果关系的随机顺序投递，这个数组总是收敛。按原样重放位置，没有一次会话收敛。",
    "Cursors raise the same question. <bookmark mark='a'/> B's":
        "光标提出了同样的问题。<bookmark mark='a'/>B 的光标位于 sat 的 s 之前。如果存成一个偏移量8，一旦 A 在前面打出 big，它就指进了 cat 里面。"
        "<bookmark mark='b'/>如果锚定在 s 的名字上，它就随着文本移动。<bookmark mark='c'/>在线状态，也就是谁在这里、每个光标在哪里，"
        "共享那些连接，但从不记入日志：丢失的一次更新会被下一次取代。<bookmark mark='d'/>那么该选哪一个？转换让操作和文档都保持很小，但需要一台服务器来确定顺序。"
        "<bookmark mark='e'/>CRDT 以任何顺序合并，离线也行，点对点也行，就像 Yjs 和 Automerge 那样，代价是文档要保存的名字和墓碑，"
        "正如第39部分所测量的。",
    # ------------------------------------------------------------------ s11_kv
    "Chapter ten. A Dynamo-style key-value store.":
        "第十章：Dynamo 式键值存储。",
    "In 2007 Giuseppe DeCandia and colleagues at Amazon described":
        "2007年，Amazon 的 Giuseppe DeCandia 和同事描述了 Dynamo，也就是购物车背后的存储。<bookmark mark='a'/>即使在机器和网络出故障时，"
        "往购物车里添加商品也必须成功。<bookmark mark='b'/>接口是两个调用，get 和 put，带着一个携带版本信息的上下文。<bookmark mark='c'/>延迟按第99.9百分位数来承诺，"
        "而不是平均值：在论文的例子里是300毫秒。<bookmark mark='d'/>没有主节点。每个节点都是平等的，集群一次增加一台机器。<bookmark mark='e'/>在餐巾纸上，"
        "10亿个2千字节的值，存3份，放在半满的1太字节磁盘上，需要12台机器。",
    "Dynamo partitions keys by consistent hashing, from Part 39.":
        "Dynamo 用第39部分的一致性哈希来划分键。<bookmark mark='a'/>键和节点被哈希到同一个环上，每台机器有许多虚拟节点，把负载拉平。<bookmark mark='b'/>从一个键出发顺时针走："
        "遇到的前 N 个不同的节点，这里是3个，保存它的副本。这就是它的偏好列表。<bookmark mark='c'/>一次 put 发往第一个节点，也就是协调者，它在本地写入，"
        "并转发给其他节点。一旦有 W 份副本写好，这里是2份，它就作答；第三份随后追上。一次 get 同样等待 R 个回复。<bookmark mark='d'/>而增加一台机器，"
        "只会移动它的新弧段上的键。",
    "How many replies are enough? <bookmark mark='a'/> If a write":
        "多少个回复才够？<bookmark mark='a'/>如果一次写等待 W 份副本，一次读等待 R 份，而 R 加 W 大于 N，那么每个读集合都与每个写集合相交，"
        "所以一次读总能遇到最新的写。3、2、2 是 Dynamo 论文报告的常见设置。<bookmark mark='b'/>如果 R 和 W 都是1，这些集合就可能错过彼此。"
        "<bookmark mark='c'/>我们用第39部分的复制延迟模型模拟了读。在一次写被确认之后立刻读，N 为3、R 和 W 为1时，百分之53的读返回旧值；"
        "10毫秒之后，是百分之19。<bookmark mark='d'/>用相交的法定人数，从来不会。小的法定人数用过时换来速度。",
    "At this scale machines fail constantly, and Dynamo keeps":
        "在这样的规模上，机器无时无刻不在出故障，而 Dynamo 在故障中照样写入。<bookmark mark='a'/>假设键的偏好列表里的 D 宕机了。协调者不拒绝，"
        "而是把 D 的那份副本发给下一个健康的节点 F，附上一条提示，说明它是给谁的：这就是宽松法定人数。<bookmark mark='b'/>D 恢复后，F 把副本交还给它，"
        "并删除自己的那份。这就是提示移交。<bookmark mark='c'/>副本仍然会渐渐不一致，所以它们在后台比较 Merkle 树，也就是建在各自键范围上的哈希树。"
        "<bookmark mark='d'/>根相等就意味着数据相等。哪里哈希不同，就往下走，只交换那些范围：代价随差异增长，而不随数据量增长。",
    "Because any node can accept a write, two clients can update":
        "因为任何节点都能接受写入，在网络分裂时，两个客户端可能更新同一个购物车。<bookmark mark='a'/>Dynamo 给每个版本打上一个版本向量，也就是第38部分的向量时钟，"
        "每个协调节点一个计数器。<bookmark mark='b'/>这里有两个版本经由不同的节点从第二个版本派生出来，而且彼此都没见过对方。<bookmark mark='c'/>一次 get 把两者都作为兄弟版本返回，"
        "购物车取并集来合并它们；正如论文所指出的，一件被删除的商品可能会回来。<bookmark mark='d'/>法定人数的大小是一个旋钮，一端是快、永远可写但有时过时，"
        "另一端是新鲜但更慢。<bookmark mark='e'/>Dynamo 选择了可用性，Cassandra 和 Riak 也跟着这样做。而第八章的支付账本做不到。",
    # ------------------------------------------------------------------ s12_metrics
    "Chapter eleven. A metrics pipeline.":
        "第十一章：指标流水线。",
    "Every service in a large system reports numbers about":
        "大型系统里的每个服务都会报告关于自己的数字：请求、错误、延迟、队列深度。<bookmark mark='a'/>每个样本是一个指标的名字、一组标签、一个时间和一个值。"
        "<bookmark mark='b'/>代理程序抓取或接收这些样本，把它们推进一个日志，也就是第46部分的日志，它能吸收突发。摄入器按序列的哈希给它们分片，并把它们追加到一个时序存储里，"
        "而一个降采样器把较旧的数据移到对象存储。<bookmark mark='c'/>这种工作负载很不寻常。写远远多于读，样本按时间顺序到达，而且从不更新，最近的数据被读得最多，"
        "而查询要在时间和标签上做汇总。",
    "The hard part of a metrics system is not the rate of samples":
        "指标系统的难点不在样本的速率，而在序列的数目。<bookmark mark='a'/>一条序列是一个指标的名字，加上它每个标签的一个值，而每一种不同的组合都单独存储。"
        "<bookmark mark='b'/>从50个服务开始。给每个请求标上它的端点，每个服务40个，就有2000条序列；再标上状态，1万2千条；再标上区域，9万6千条。"
        "<bookmark mark='c'/>再加上 pod，有200个，一个指标就变成了1920万条序列。<bookmark mark='d'/>再加上一个用户标识符，"
        "有100万个用户，那就是大约19万亿条，没有哪个时序存储能装得下。关于单个用户的问题，属于日志和追踪。",
    "Now the napkin. <bookmark mark='a'/> Take those nineteen":
        "现在来看餐巾纸。<bookmark mark='a'/>取那1920万条序列，每10秒对每条采样一次：大约每秒200万个样本，每天1660亿个。<bookmark mark='b'/>直接存储，"
        "时间8字节、值8字节，那就是每天超过2.5太字节。<bookmark mark='c'/>Facebook 的 Gorilla，由 Tuomas Pelkonen 和同事在2015年描述，"
        "把样本平均压缩到每个1.37字节。<bookmark mark='d'/>时间戳以稳定的节奏到达，所以它存储间隔的变化量，通常是零，只用一位。<bookmark mark='e'/>值变化缓慢，"
        "所以它存储每个值与前一个值的异或，通常也是零。这就把我们的一天降到了大约227吉字节。",
    "Old data is read less often, and less finely, so it is":
        "旧数据被读得更少，也读得更粗，所以要降采样。<bookmark mark='a'/>这是一条序列一小时的数据，10秒分辨率，360个点。<bookmark mark='b'/>把它切成5分钟的桶，"
        "每个桶保留4个数：最小值、最大值、总和和计数。<bookmark mark='c'/>只看平均值的话，这个尖峰就会被藏起来；最大值保住了它。总和和计数仍然能在任何更长的窗口上给出精确的平均值和速率。"
        "<bookmark mark='d'/>但百分位数不能合并：两个第99百分位数的平均值，不是一个第99百分位数。对于延迟，在每个桶里保留一个直方图，或者一个可合并的草图，"
        "第50部分会构建它。",
    "Put together, the store keeps tiers. <bookmark mark='a'/>":
        "合在一起，存储保留几个层级。<bookmark mark='a'/>最近15天是完整的10秒分辨率，放在内存和快速磁盘上。<bookmark mark='b'/>90天的1分钟桶放在普通磁盘上，"
        "<bookmark mark='c'/>2年的1小时桶放在廉价的对象存储里，也就是第45部分的大对象存储。<bookmark mark='d'/>对一条序列来说，"
        "这是大约70万个数，而不是630万个：少了将近9倍，而每一块仪表盘仍然画得出来。<bookmark mark='e'/>权衡在于细节与成本之间，而最昂贵的旋钮是基数，"
        "所以各个团队都会分到一份序列预算。第50部分正是在这条流水线上构建它的服务级目标和告警。",
    # ------------------------------------------------------------------ s13_job
    "Chapter twelve. The Job at a million books a day.":
        "第十二章：每天100万本书的那项任务。",
    'f"Scale the Job up to a million books a day.':
        "把那项任务扩大到每天100万本书。<bookmark mark='a'/>每天100万次上传，大约是每秒11.5次。<bookmark mark='b'/>如果每本书的结果被读20次，"
        "那就是大约每秒230次读，而有一个缓存回答其中的百分之60，大多数读不花任何代价。<bookmark mark='c'/>在平均值3倍的晚高峰，工作进程每秒必须统计大约{j['peak_work_rps']:.0f}本书"
        "。每本书80毫秒，并让它们保持百分之60的忙碌，好让队列保持很短，那就是{j['servers']}个工作进程。<bookmark mark='d'/>而存储文本及其结果，"
        "每本书600千字节，每年大约增长{j['storage_tb_per_year']:.0f}太字节。",
    'f"Then we simulated an hour at the peak. <bookmark':
        "然后我们模拟了高峰时的一个小时。<bookmark mark='a'/>到达工作进程的计数，中位数大约在{j['p50_ms']:.0f}毫秒内完成，第99百分位数大约是{j['p99_ms']:.0f}毫秒："
        "这是指数分布服务时间的长尾，而不是排队的长尾，因为工作进程只有百分之60的时间在忙。<bookmark mark='b'/>按第45部分的标价租用{j['servers']}个工作进程，"
        "每月大约花费{j['monthly_dollars']:,.0f}美元，大约是每本书百分之一美分。<bookmark mark='c'/>存储、网络，尤其是运行它的人，"
        "花费会更多。但计数本身，这个系列从第6部分起一直在优化的那件事，现在几乎是免费的。",
    'f"The ledger gets row eighteen. <bookmark mark=':
        "账本添上第18行。<bookmark mark='a'/>在这个服务上，30部小说就是30个并行运行的请求，而30次计数中最慢的那个决定了时间：大约三分之一秒，"
        "花费大约千分之{row['dollars'] * 1000:.0f}美元。<bookmark mark='b'/>第6部分的单台 Pebble 用了280秒。这个系列介于两者之间的每一层，"
        "流水线、缓存、编译器、算法、网络和服务，都藏在那个倍数里的某个地方。",
    # ------------------------------------------------------------------ s14_frontier
    "Chapter thirteen, the frontier. What do real outages teach,":
        "第十三章：前沿。真实的中断事件教给我们哪些设计会遗漏的东西？",
    "Real outages are studied the way accidents are. <bookmark":
        "真实的中断事件像事故一样被研究。<bookmark mark='a'/>Ding Yuan 和同事在2014年分析了5个被广泛使用的分布式系统中的故障，发现大多数灾难性的故障，"
        "来自对本身并不致命的错误处理不当，而且往往发生在从来没有任何测试运行过的代码里。<bookmark mark='b'/>Google 的站点可靠性工程师估计，他们大约百分之70的中断是由对线上系统的变更引起的："
        "部署、配置和迁移。<bookmark mark='c'/>而 Haryadi Gunawi 和同事阅读了几百份公开的云服务中断报告：升级、配置、过载和级联故障反复出现；"
        "单纯的硬件故障很少独自引起中断。<bookmark mark='d'/>设计是为顺利路径画的。中断却存在于错误路径、变更，以及各个构件之间的耦合之中。",
    "Every design in this part was a set of choices among the":
        "这一部分中的每个设计，都是在同样几种权衡之间做出的一组选择。<bookmark mark='a'/>它必须有多一致，从信息流的最终一致，到账本的严格一致。它必须多快作答。"
        "什么主导它的成本：对视频是存储和带宽，对信息流是扇出。以及它带有多少复杂性，这也就是在运行中有多少东西可能出错。<bookmark mark='b'/>这张表是一个总结，"
        "而不是一次测量。它的要点是，没有哪个设计在每一列上都好，而一个好的设计知道自己放弃了哪些列。",
    "System design is starting to become a subject of research in":
        "系统设计正开始成为一个独立的研究课题。<bookmark mark='a'/>轻量级的形式化模型，用 TLA+ 或 P 语言写成，在写代码之前就被编写出来并做模型检验，"
        "正如 Amazon 和 Microsoft 现在对存储和消息服务所做的那样。<bookmark mark='b'/>确定性模拟让整个系统在模拟的网络、磁盘和时钟上运行，"
        "从一个随机种子注入故障，这样每个缺陷都能被重放。<bookmark mark='c'/>还有一些工具正在出现，它们根据需求提出设计和容量方案，其中包括语言模型，"
        "它们值得像第40部分的自动作者那样谨慎对待。<bookmark mark='d'/>尚不存在的，是一门设计的演算：具有已知保证的构件，组合成系统，而系统的保证随之得出。",
    "Open problems. <bookmark mark='a'/> Deriving a whole":
        "未解决的问题。<bookmark mark='a'/>从各个构件的保证，推导出整个系统的延迟和一致性。<bookmark mark='b'/>在生产环境发现之前，"
        "找出那些处理不当的非致命错误。<bookmark mark='c'/>对给定的排序质量，以最低的成本构建时间线。<bookmark mark='d'/>还有在带宽未知时，"
        "对重新缓冲有保证的码率自适应。<bookmark mark='e'/>这一部分的研究题要求：对一张具有给定幂律、给定读写比的关注者图，找出按每个用户、每条帖子来选择的最佳扇出策略，"
        "并证明它是最佳的。",
    # ------------------------------------------------------------------ s15_outro
    "What we built in this part. A shortener whose identifiers":
        "这一部分我们构建了什么。一个短网址服务，它的标识符长度由对数确定，并由生日界来保护。一个信息流，它的扇出方式在幂律图上选定，对大多数用户用推，对名人用拉。一个爬虫，"
        "它之所以快，只是因为它同时对许多主机都很有礼貌。一个派单系统，它分批指派乘客，而不是抢最近的司机。作为控制回路的码率自适应，在质量和卡顿之间权衡。一个账本，它的分录加起来永远是零，"
        "它的支付只扣款一次。会收敛的编辑器。还有那项任务，每天100万本书，每本书百分之一美分。一个思想贯穿其中：每个设计都是少数几个困难的思想，而你以前都见过它们。",
    "Where this comes back. Part 50 runs these systems, with":
        "这些内容会在哪里再出现。第50部分运行这些系统，靠的是服务级目标、事故响应和容量规划。第51部分打开流媒体服务背后的图形和视频流水线。第54部分证明协议和账本是正确的。"
        "第55部分追问我们能否信任这些系统所运行的软件。而第59部分回到支撑这一切的分布式算法理论。",
    "In practice. Write requirements and do the napkin arithmetic":
        "实践中。在画任何方框之前，先写下需求，做餐巾纸算术。找出问题中那个困难的部分，把你的设计精力花在那里。说出你做的每一个权衡，以及你为它放弃了什么。设计错误路径和变更的部署方式，"
        "而不只是顺利路径。还有，在构建之前，先在负载和故障下模拟这个设计。",
    "Six problems, with full solutions in the part's notes. Pause":
        "六道习题，完整解答在这一部分的笔记里。可以在任何一道上暂停。第五道是构建题：给一个三副本的存储加上提示移交，并测量当一个节点被切断时它带来了什么。最后一道标有星号，"
        "是研究题：在幂律图上可证明地使信息流的工作量最小的扇出策略。",
    "Next time, Part 50: keeping it running. A system is only as":
        "下一次，第50部分：让它持续运行。一个系统的好坏取决于它最糟糕的那一小时，而可靠性工程把这一点变成数学：串联和并联组合起来的可用性，让可靠性成为一种可以花费的资源的错误预算，"
        "作为假设检验的告警，还有事故，以及从中学习的事后复盘。",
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
