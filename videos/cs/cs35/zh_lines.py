"""Chinese narration for cs35: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第35部分：数据库"

CHAPTERS = {
    "Hook": "一行 SQL",
    "Codd": "1. 问要什么，而不是怎么做",
    "Algebra": "2. 关系代数",
    "Normal": "3. 依赖与范式",
    "Iterators": "4. 查询是怎样运行的",
    "Joins": "5. 连接，一页一页地算",
    "Optimizer": "6. 优化器",
    "Estimation": "7. 猜测大小",
    "Indexes": "8. 索引",
    "Txn": "9. 事务",
    "Locking": "10. 两阶段锁",
    "Mvcc": "11. 乐观与快照",
    "Isolation": "12. 隔离级别",
    "Aries": "13. 恢复：ARIES",
    "Columns": "14. 列存储",
    "OurDb": "15. 我们的数据库运行任务",
    "Frontier": "16. 前沿：连接、猜测与保证",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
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
    "Here's the classic example. A hospital needs at least one doctor on call. Alice and Bob are both on call, and both feel ill.":
        "这是经典的例子。一家医院要求至少有一位医生值班。爱丽丝和鲍勃都在值班，也都觉得不舒服。<bookmark mark='a'/>两人各运行同样的事务：数一数值班的医生，如果有两位，就把自己撤下来。<bookmark mark='b'/>在快照隔离下，两者从同一个快照开始，都数到二。爱丽丝把自己撤下来，鲍勃也把自己撤下来。<bookmark mark='c'/>我们在自己的数据库里，用每个隔离级别各跑了一遍。在读已提交和快照隔离下，两者都提交了，没有人值班。<bookmark mark='d'/>他们写的是不同的行，所以先提交者胜的规则从未触发。可要是一先一后，第二个就会数到一，留下来。这叫写偏斜。在可串行化级别，用两阶段锁，其中一个被中止，规则得以保持。",
    # ------------------------------------------------------------------ the opening
    "In practice, start with PostgreSQL. Use SQLite inside a program, and DuckDB for analysis on one machine. When a query is slow, run EXPLAIN ANALYZE and compare the estimated rows with the actual ones: a large gap means stale statistics, or correlated columns. Index the columns your queries filter, join and sort on, but every index slows every write. Know your isolation level. It's usually read committed. When a rule spans several rows, like the doctors on call, use serializable, and retry on aborts. And normalize first.":
        "在实践中，从 PostgreSQL 开始。在程序内部用 SQLite，在单机上做分析用 DuckDB。查询慢时，运行 EXPLAIN ANALYZE，比较估计的行数和实际的行数：差距大，说明统计信息过时了，或者列之间有相关性。为查询用来过滤、连接和排序的列建索引，但每个索引都会拖慢每一次写。了解你的隔离级别，通常是读已提交。当一条规则跨越多行时，比如值班的医生，就用可串行化，并在中止时重试。还有，先规范化。",
    # ------------------------------------------------------------------ the opening
    "There are four classic ways to join. Three of them are the socks.":
        "经典的连接方法有四种。其中三种就是配袜子。<bookmark mark='a'/>块嵌套循环翻遍整堆。它什么都不需要：不要索引，也不要顺序。<bookmark mark='b'/>索引嵌套循环：对 R 的每一行，到 S 上的索引里查它的键。每次查找花一两页，所以当 R 很小时它最好。<bookmark mark='c'/>排序归并：用第16部分的外部归并排序把两张表都按连接键排好，再一起走一遍。代价是排序的那几趟，但输出是有序的，后面的步骤可能正需要。<bookmark mark='d'/>哈希连接就是分小堆。把两张表都哈希进磁盘上的桶，使匹配的行落在相应的桶里，再在内存里逐对连接。它来自东京的 Grace 数据库机器。每一页被读一次、写一次、再读一次：三倍的 M 加 N，只要每个桶都放得进内存。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "Long school photographs used to be taken by a camera that turned slowly from left to right.":
        "从前拍全校长条合影，用的是一台从左慢慢转到右的相机。<bookmark mark='a'/>于是就有人站在最左边，等镜头转过去，再从后面跑到最右边。<bookmark mark='b'/>一个学生，在同一张照片里出现了两次。<bookmark mark='c'/>相机看的时候，世界动了。数据库应该让你看到多少这样的事？",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "A big airport has hundreds of gates, and you find yours without asking.":
        "一座大机场有几百个登机口，你不用问人就能找到自己的。<bookmark mark='a'/>第一块牌子告诉你哪座航站楼。第二块告诉你哪条走廊。第三块告诉你哪扇门。<bookmark mark='b'/>每块牌子都排除掉几乎所有别的地方。<bookmark mark='c'/>要是每块牌子有一百个选项，三块就够找一百万扇门。十亿行数据，能不能也立这样的牌子？",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "You'll meet all of this again. Part 39 stretches transactions across machines. Part 43 builds services on top of a database. Part 46 turns the write-ahead log into a stream that other systems follow, and builds warehouses on column stores. Part 47 scales the inverted index to the web. And Part 48 puts shards, replicas and caches in front of a database.":
        "这些你都会再遇到。第39部分把事务扩展到多台机器上。第43部分在数据库之上构建服务。第46部分把预写日志变成一条供其他系统跟随的流，并在列存储上建数据仓库。第47部分把倒排索引扩展到整个网络。第48部分则在数据库前面放上分片、副本和缓存。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "Storing columns apart has a second payoff: they squash down.":
        "把列分开存，还有第二个好处：它们能压得很小。<bookmark mark='a'/>有一列写着每个词来自哪本书。行是按书的顺序排的，所以它只是三十段长长的连续值。每段只存一次，四百六十万个值、三十七兆字节，就变成了四百八十字节。<bookmark mark='b'/>词这一列有五万八千个不同值，所以每个都可以换成指向字典的十六位编码。二十四兆字节变成不到十兆。<bookmark mark='c'/>一列装的是同一种类型的值，常常有序，常常重复，所以它的熵远低于一行混杂的字段。<bookmark mark='d'/>更好的是，你可以直接在压缩形式上计算：一段的和就是它的值乘以它的长度。<bookmark mark='e'/>迈克尔·斯通布雷克的 C-Store 在2005年展示了这一切。如今几乎每个分析系统都按列存储：Parquet 文件、BigQuery、Snowflake、ClickHouse，还有 DuckDB，它像 sqlite 一样在程序内部运行。",
    # ------------------------------------------------------------------ the opening
    "Recovery makes three passes.":
        "恢复分三趟。<bookmark mark='a'/>分析趟正向读日志，推断出内存里原来有什么。哪些事务还在运行？这里只有 T1，即失败者。哪些页可能还没到磁盘？这告诉重做从哪里开始。<bookmark mark='b'/>重做趟再次正向读，重演历史。它施加每一个记录下的更新，连失败者的也算，除非页自己的序号表明修改已经在那里了。四个更新被重做，五个被跳过。现在各页恰好回到崩溃那一刻的样子。<bookmark mark='c'/>然后撤销趟反向走过失败者的记录，11，然后 5，然后 1，恢复修改前的值。<bookmark mark='d'/>每次撤销也记进日志，写成一条补偿记录，说明从哪里继续。如果机器在恢复中崩溃，下一次恢复会重做这些记录，而绝不会把同一个修改撤销两次。<bookmark mark='e'/>结果恰好是已提交的状态。",
    # ------------------------------------------------------------------ the opening
    "Part 34 made a file system survive crashes with a journal. A database needs more, and the standard answer is ARIES, published in 1992 by C. Mohan and colleagues at IBM.":
        "第34部分用日志让文件系统挺过崩溃。数据库要求更高，标准答案是 ARIES，由 IBM 的 C. 莫汉和同事在1992年发表。<bookmark mark='a'/>页在内存里被修改，什么时候方便就什么时候写回。就连未提交事务改过的页也可以写盘。这叫窃取。所以崩溃之后，磁盘上可能有必须撤销的修改。<bookmark mark='b'/>而且提交不等数据页写盘。这叫不强制。所以磁盘上可能缺少已提交的修改，必须重做。<bookmark mark='c'/>两者之所以安全，靠的是记分员的规矩，预写日志：每个修改都先写进日志，一个页只有在它的日志记录写盘之后才能写盘。事务的提交记录写到磁盘上，它就提交了。<bookmark mark='d'/>每条日志记录有一个序号、所属事务、页、修改前后的值，以及指向该事务上一条记录的指针。每个页则记得最后一次修改的序号。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "SQL lets each transaction choose how much it's willing to see move.":
        "SQL 让每个事务选择：愿意看到多少东西在动。<bookmark mark='a'/>我们的数据库有六个级别。我们把五种经典异常各写成一个小程序，在每个级别下运行，记下它是否发生。<bookmark mark='b'/>脏读看到了一个后来被回滚的写。不可重复读两次读同一项，得到两个值。丢失更新我们见过了。幻读是在两次计数之间冒出来的一行。写偏斜就是那两位医生。<bookmark mark='c'/>读未提交什么都允许。读已提交是 PostgreSQL、Oracle 和 SQL Server 的默认级别，只阻止脏读。可重复读给读过的东西加锁，阻止了幻读以外的一切。快照隔离阻止了幻读，却没阻止写偏斜。最后这两个在不同的地方失败，所以谁也不比谁强。<bookmark mark='d'/>只有可串行化的级别，无论靠锁还是靠 SSI，才阻止了全部五种。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "When are two transactions, mixed together, still correct? We need the order in which their steps happen. That's called a schedule.":
        "两个事务混在一起执行，什么时候还算正确？我们需要知道各步发生的顺序。这叫做调度。<bookmark mark='a'/>这里是两笔存款。每个都读 x，加上一点，再写回去。两者都读到旧余额，两者都写。第二次覆盖了第一次，一笔存款丢了。又是那份宾客名单。<bookmark mark='b'/>如果两步来自不同的事务、涉及同一项、且至少有一步是写，它们就冲突。这时顺序就要紧了。从先发生的那个画一条箭头。<bookmark mark='c'/>这里 T1 在 T2 写 x 之前读了 x，T2 又在 T1 写 x 之前读了 x。箭头双向：一个环。没有哪种一先一后的顺序会得到这个结果。<bookmark mark='d'/>这是另一种混合，涉及 x 和 y。每个冲突都是 T1 在先，所以它等同于先运行 T1，再运行 T2。<bookmark mark='e'/>埃斯瓦兰、格雷、洛里和特雷格在1976年证明：一个调度是冲突可串行化的，当且仅当它的图没有环。",
    # ------------------------------------------------------------------ the opening
    "Finding the key is only half of the work. Then you have to fetch the rows.":
        "找到键只是一半的工作。然后还得把行取出来。<bookmark mark='a'/>取从 whale 到 whales 的所有词：任务的四百六十万行中的一千七百行。<bookmark mark='b'/>表是按书的顺序存放的，所以这些行散落在966个不同的页上，每两行就超过一页。<bookmark mark='c'/>如果表按词排序，用数据库的话说就是聚簇，同样的行会挤在十八页上。少了五十倍。<bookmark mark='d'/>但一张表只能有一种顺序，所以只能在一个键上聚簇。优化器在权衡索引时会把这一点算进去。<bookmark mark='e'/>别的活需要别的索引：哈希索引只管等值，位图索引用于分析，第34部分的 LSM 树用于大量写入，倒排索引用于文本。<bookmark mark='f'/>而如果索引里已经有查询所需的全部列，就根本不用读表。",
    # ------------------------------------------------------------------ the opening
    "Nearly every database builds its signs as a B-tree, invented by Rudolf Bayer and Edward McCreight in 1972. This is the variant called the B-plus tree. We insert twelve words from Moby Dick into a tiny one, where each node holds at most three keys.":
        "几乎每个数据库都用 B 树来立这些牌子，它由鲁道夫·拜尔和爱德华·麦克雷特在1972年发明。这里是叫做 B+ 树的变体。我们把《白鲸》里的十二个词插入一棵很小的树，每个节点最多放三个键。<bookmark mark='a'/>头三个按顺序进同一个叶子。<bookmark mark='b'/>第四个放不下了。叶子一分为二，右半边第一个键的副本升上去，进入新的根，当作路牌：较小的键往左，其余的往右。<bookmark mark='c'/>插入越多，分裂越多，每次分裂都给根添一块路牌。<bookmark mark='d'/>根满了，它也会分裂，上面出现一个新的根。树只在那里长高，所以每个叶子总在同样的深度。<bookmark mark='e'/>查找时，从根开始跟着牌子往下走，每层一个节点。<bookmark mark='f'/>所有的键都在叶子里，按顺序连在一起。所以查一个范围，就先找到第一个键，再沿着叶子走。",
    # ------------------------------------------------------------------ the opening
    "With several joins, the guesses pile up.":
        "连接一多，猜测就层层累加。<bookmark mark='a'/>每个连接的大小都根据前面的估计来估计，所以误差会相乘。我们的链式查询就在漂移：猜四百行，实际来了376行，然后是343行，到最后，猜三万九千，实际两万。<bookmark mark='b'/>约安尼迪斯和赫里斯托杜拉基斯在1991年证明，这样的误差可以随连接的数目指数增长。<bookmark mark='c'/>2015年，维克托·莱斯和同事用真实数据测试了真实的优化器。在每个系统里，他们都发现了相差一万倍甚至更多的估计。<bookmark mark='d'/>救了我们的是：计划只要够好就行，而差两倍很少会改变选择。<bookmark mark='e'/>真的改变了选择时，如今的系统会在查询中途重新规划，或者对数据采样，或者从经验中学习。前沿就在那里。",
    # ------------------------------------------------------------------ the opening
    "In 1979 Patricia Selinger's team at IBM found the clever way, for System R. Nearly every optimizer since descends from it.":
        "1979年，IBM 的帕特里夏·塞林格团队为 System R 找到了那个聪明的办法。此后几乎每个优化器都源于它。<bookmark mark='a'/>从小的表集合往大的做。对每个集合，只保留恰好连接这些表的最便宜的计划。<bookmark mark='b'/>要为一个集合做计划，就拿掉一张表。其余表的最佳计划已经知道了。再用每种算法把这张表连回去，保留最好的结果。<bookmark mark='c'/>这是第19部分的动态规划。它之所以成立，是因为一个集合的最佳计划由其各部分的最佳计划构成。<bookmark mark='d'/>还有一处改进：一个更贵的计划如果输出是有序的，也许值得保留，因为后面的归并连接或 ORDER BY 能免费得到顺序。塞林格称之为有趣的顺序。<bookmark mark='e'/>我们的优化器就是这样做的。它给395个计划算了代价，而全部尝试要一千二百个，并找到了同一个计划：从 a 的十行开始，沿着链连接下去。表再多一些，差距就变得像天文数字。",
    # ------------------------------------------------------------------ the opening
    "There are four classic ways to join, and you've met three of them with the socks.":
        "经典的连接方法有四种，其中三种你在袜子那里见过了。<bookmark mark='a'/>块嵌套循环翻遍整堆。它什么都不需要：不要索引，也不要顺序。<bookmark mark='b'/>索引嵌套循环：对 R 的每一行，到 S 上的索引里查它的键。每次查找花一两页，所以当 R 很小时它最好。<bookmark mark='c'/>排序归并：用第16部分的外部归并排序把两张表都按连接键排好，再一起走一遍。代价是排序的那几趟，但输出是有序的，后面的步骤可能正需要。<bookmark mark='d'/>哈希连接就是分小堆。把两张表都哈希进磁盘上的桶，使匹配的行落在相应的桶里，再在内存里逐对连接。它最初是为东京的 Grace 数据库机器构建的。每一页被读一次、写一次、再读一次：三倍的 M 加 N，只要每个桶都放得进内存。",
    # ------------------------------------------------------------------ the opening
    "In a small town, find three people who all know one another.":
        "在一座小镇上，找出互相都认识的三个人。<bookmark mark='a'/>你可以从每个人的朋友两两配对开始。对大多数人来说，没几对。<bookmark mark='b'/>可镇长认识一千个人，而一千个人能配出将近五十万对。<bookmark mark='c'/>其中几乎每一对都互不相识。答案也许很短，你却在半路上干了一大堆活。",
    # ------------------------------------------------------------------ the opening
    "Two cooks are asked for the same soup. Neither is told how.":
        "两位厨师接到同样的一道汤。谁也没告诉他们怎么做。<bookmark mark='a'/>他们切菜的顺序不同，用的锅也不同。一个花了七分钟，另一个两分钟。<bookmark mark='b'/>两碗你都尝了，分不出来。<bookmark mark='c'/>这既说明了汤，也说明了厨师。我们马上要把同样的一行命令交给两个数据库。",
    # ------------------------------------------------------------------ the opening
    "A school keeps one card per pupil, with sixteen facts on it: name, birthday, shoe size, and so on.":
        "一所学校给每个学生建一张卡，上面有十六项信息：姓名、生日、鞋码，等等。<bookmark mark='a'/>要查一个学生，抽出一张卡。完美。<bookmark mark='b'/>现在有人问一百万个学生的平均身高。你得翻一百万张卡，每张上面有十五项都用不着。<bookmark mark='c'/>要是有一张长长的纸，上面只有身高，那该多好。",
    # ------------------------------------------------------------------ the opening
    "It's the last quarter of a basketball game, and the power fails. The scoreboard is blank.":
        "篮球赛打到最后一节，停电了。记分牌一片漆黑。<bookmark mark='a'/>可记录台前坐着一位拿铅笔的记分员，每进一个球，他都先记在纸上，牌子才变。<bookmark mark='b'/>所以从纸的最上面开始，全部重新加一遍。<bookmark mark='c'/>然后划掉最后一个球，因为裁判始终没有确认它。比分回来了，一分不差。",
    # ------------------------------------------------------------------ the opening
    "The long school photograph used to be taken by a camera that turned slowly from left to right.":
        "从前拍全校长条合影，用的是一台从左慢慢转到右的相机。<bookmark mark='a'/>所以总有人站在最左边，等镜头转过去，再从后面跑到最右边。<bookmark mark='b'/>一个学生，在同一张照片里出现了两次。<bookmark mark='c'/>相机没有坏。是它看的时候，世界动了。数据库应该让你看到多少这样的事？",
    # ------------------------------------------------------------------ the opening
    "You sit in a café with this morning's newspaper.":
        "你坐在咖啡馆里，拿着今天早上的报纸。<bookmark mark='a'/>在城市另一头，他们已经在写明天的了。他们不等你看完。也没有人因为新闻变了，就从你手里把第五版抽走。<bookmark mark='b'/>你手里的有一点旧。但每一版都属于同一个早晨。<bookmark mark='c'/>数据库能不能给每位读者一份自己的版次？",
    # ------------------------------------------------------------------ the opening
    "Two painters, one corridor, two walls that must match. One has green paint, the other blue.":
        "两个油漆工，一条走廊，两面墙必须一样。一个拿着绿漆，一个拿着蓝漆。<bookmark mark='a'/>绿的刷完左墙，去刷右墙。蓝的跟在后面，把左墙又刷了一遍。然后两人相遇，又换了过来。<bookmark mark='b'/>结果可能一面绿，一面蓝。<bookmark mark='c'/>现在规定，每个人必须先占下两面墙，才可以放开其中任何一面。走廊要么全绿，要么全蓝。总是一样的。",
    # ------------------------------------------------------------------ the opening
    "Two people are planning a party, and each has a copy of the guest list.":
        "两个人在筹备聚会，每人手里有一份宾客名单。<bookmark mark='a'/>安娜加了两个名字，发给大家。本在自己那份旧的上面加了另外三个，也发给大家。<bookmark mark='b'/>第二份名单取代了第一份。安娜的两位朋友始终没收到邀请。<bookmark mark='c'/>两个人都没干傻事。单独看，每份名单都没问题。那么到底哪里出了错？计算机又怎样才能察觉？",
    # ------------------------------------------------------------------ the opening
    "A big airport has hundreds of gates, and you find yours without asking anyone.":
        "一座大机场有几百个登机口，你不用问人就能找到自己的。<bookmark mark='a'/>第一块牌子告诉你哪座航站楼。第二块告诉你哪条走廊。第三块告诉你哪扇门。<bookmark mark='b'/>每块牌子都一下子排除掉几乎所有你不要的。<bookmark mark='c'/>要是每块牌子有一百个选项，三块牌子就够找一百万扇门。给十亿行数据，你会怎样立这样的牌子？",
    # ------------------------------------------------------------------ the opening
    "In some town, one person in ten owns a dog, and one in ten owns a dog lead.":
        "在某个小镇，十个人里有一个养狗，十个人里有一个有牵狗绳。<bookmark mark='a'/>那么两样都有的人有多少？乘一下，一百个人里有一个。<bookmark mark='b'/>可你知道不是这样。有绳子的就是养狗的那些人。大约还是十个里有一个。<bookmark mark='c'/>算式没错，答案却小了十倍。数据库一天到晚都在做这样的猜测。",
    # ------------------------------------------------------------------ the opening
    "You have five errands in town: bank, post, butcher, chemist, and ice cream.":
        "你在城里有五件事要办：银行、寄信、买肉、买药，还有冰淇淋。<bookmark mark='a'/>先买冰淇淋，到家就成汤了。所以顺序很要紧。<bookmark mark='b'/>五件事有一百二十种顺序。有兴趣可以在纸上全试一遍。<bookmark mark='c'/>十二件事就有将近五亿种。谁也看不完，可偏偏有个聪明的办法能找到最好的那种。",
    # ------------------------------------------------------------------ the opening
    "Forty clean socks in a heap, and you want pairs.":
        "四十只干净袜子堆成一堆，你想配成双。<bookmark mark='a'/>拿起一只，在整堆里找它的另一只，再从头来。这要花一个晚上。<bookmark mark='b'/>或者先按颜色排成一长溜，再从头走一遍。<bookmark mark='c'/>或者扔成十个小堆，只在小堆里找。同样的袜子，同样的配对。哪种办法最好，要看你有多少袜子，床有多大。",
    # ------------------------------------------------------------------ the opening
    "After a big dinner, three people do the dishes. One washes, one dries, one puts away.":
        "一顿大餐之后，三个人洗碗。一个洗，一个擦，一个收。<bookmark mark='a'/>谁也不用等整堆洗完。一个盘子干净了，就往下传。<bookmark mark='b'/>可要是最后一个人得按大小摞盘子呢？那不等最后一个盘子到手，她就完不了工。<bookmark mark='c'/>大多数活可以边做边传。少数几样必须等齐。数据库查询就是这样一条流水线。",
    # ------------------------------------------------------------------ the opening
    "Your grandmother's phone number is on the fridge, in the address book, and on a note in the car.":
        "奶奶的电话号码贴在冰箱上，写在通讯录里，车里还有一张便条。<bookmark mark='a'/>后来她搬了家，换了新号码。三处里你改了两处。<bookmark mark='b'/>半年以后，你困在高速公路上，打给了一个陌生人。<bookmark mark='c'/>你没有写错什么。你只是把一件事写在了三个地方。设计得不好的表，大多得的是同一种病。",
    # ------------------------------------------------------------------ the opening
    "You have a list of wedding guests. Who needs a vegetarian meal? Cross out all the other rows.":
        "你有一份婚礼宾客名单。谁要吃素？把其他的行划掉。<bookmark mark='a'/>做座位卡，只留一列，名字。<bookmark mark='b'/>谁坐哪一桌？把宾客名单放在座位表旁边，对起来。<bookmark mark='c'/>三个简单的动作，每一个都是拿来名单，交回名单。只靠这样的动作，你能走多远？",
    # ------------------------------------------------------------------ the opening
    "Turn left at the red door, then go past the shop with the dog.":
        "“在红门那儿左转，再过了那家有狗的店。”<bookmark mark='a'/>这样的指路很好用，直到有人把门重新刷了漆。<bookmark mark='b'/>地址就不一样了。你说你想去哪儿，路线交给司机。<bookmark mark='c'/>街道可以挖开，地址照样管用。有好多年，向计算机要数据，就等于给它指路。",
    # ------------------------------------------------------------------ the opening
    "Suppose you want the twenty commonest words in thirty novels. You could write a program: cut the text into words, count them in a table, sort the table, and print the top twenty.":
        "假设你想知道三十部小说里最常见的二十个单词。你可以写一个程序：把文本切成单词，用一张表计数，给表排序，打印前二十个。<bookmark mark='a'/>其中每一步都得你自己来选。<bookmark mark='b'/>或者，你可以写下这一行。它说的是你要什么：每个单词出现了几次，最常见的二十个。它完全没说怎么做。<bookmark mark='c'/>把它交给一个存着四百六十万个单词的数据库，得到的二十个答案一模一样，<bookmark mark='d'/>在这台机器上大约两秒，而且没有任何关于表或排序的指示。",
    # ------------------------------------------------------------------ Hook
    "For thirty parts the Job has been a program":
        "三十个部分以来，任务一直是一个程序：把小说切成词，用哈希表计数，排序，打印前二十名。<bookmark mark='a'/>每一步都是手工选定的，"
        "其中的数据结构、哈希和排序，各自都是这门课的一个部分。<bookmark mark='b'/>这是同一个任务，写成一行 SQL。它只说想要什么：每个词出现了多少次，"
        "最常见的二十个。它完全不说怎么做。<bookmark mark='c'/>把小说装进数据库，成为四百六十万行，每个词一行，它给出完全相同的二十个答案，"
        "<bookmark mark='d'/>而 sqlite 在这台机器上大约两秒就答完了，关于哈希表或排序，一句指示也没有。",
    "So who decides how?":
        "那么，由谁来决定怎么做？<bookmark mark='a'/>数据库分几个阶段把查询变成计划。解析器读入 SQL；优化器考虑许多都能给出正确答案的计划，"
        "估计每个的代价；执行器运行其中最便宜的那个。<bookmark mark='b'/>这是我们为这一部分自己搭建的数据库为任务选的计划：扫描所有词，"
        "在哈希表里聚合，再用一个堆保留前二十名。它自己找到了第17部分的程序。<bookmark mark='c'/>而在下面还有第二台机器，事务管理器，"
        "它让成千上万的用户同时读写，每个人都仿佛独自在用，即使经历崩溃也一样。",
    "This is Part 35 of Computer Science, Built: Databases.":
        "这是计算机科学，从零搭建，第35部分：数据库。<bookmark mark='a'/>我们从 Codd 的想法和它所创造的代数开始，再讲好的表设计的理论。"
        "我们跟着一个查询走过迭代器和连接，测量它们的代价，看一个优化器搜索最便宜的计划，并弄清它的估计为什么会出错。我们搭一棵 B+ 树。"
        "然后是事务：并发的工作怎样才算正确，锁和快照如何做到这一点，较弱的隔离级别又放弃了什么。然后是用 ARIES 做恢复、面向分析的列存储，"
        "以及我们自己的数据库运行任务。",
    # ------------------------------------------------------------------ Codd
    "Chapter one. Ask for what, not how.":
        "第一章。问要什么，而不是怎么做。",
    "The first databases were structures you walked.":
        "最早的数据库是要你一步步走过的结构。<bookmark mark='a'/>IBM 的 IMS 建于 1960 年代，为阿波罗计划的零件清单而生，把记录存成层次："
        "图书馆里有书，书里有章。1969 年的 CODASYL 标准则用指针把记录连成网。<bookmark mark='b'/>程序要导航：取这本书；取它里面的下一章；"
        "再取，直到状态码说没有了。<bookmark mark='c'/>每个新问题都是一个新程序，得由熟悉那些指针的人来写。而如果为了速度在磁盘上重新组织数据，"
        "旧程序就全坏了。",
    "In 1970 Edgar Codd, a mathematician at IBM":
        "1970 年，IBM 的数学家 Edgar Codd 提出了另一种做法。<bookmark mark='a'/>他写道，大型共享数据库的用户，必须不必知道数据在机器里是怎样组织的。"
        "<bookmark mark='b'/>数据应当是关系：元组的集合，也就是表，没有指针，也没有顺序。<bookmark mark='c'/>表通过值相连：标识一本书的键，"
        "出现在引用它的那些行里。<bookmark mark='d'/>查询用逻辑说明结果是什么，由系统去想出怎样计算。<bookmark mark='e'/>于是物理设计，"
        "索引、布局、行的顺序，都可以改变，而不必改动任何一个查询。<bookmark mark='f'/>IBM 里很多人怀疑这能做得快。System R 和伯克利的 Ingres "
        "证明了可以，而 System R 的查询语言 SEQUEL 后来成了 SQL。",
    "We can watch data independence at work in our own database.":
        "我们可以在自己的数据库里看到数据独立性在起作用。这是一个关于小说的问题：哪些书用 whale（鲸）这个词最多？<bookmark mark='a'/>"
        "如果词这一列上没有索引，数据库就必须读遍词表的每一页：在语料的一个样本上，一千二百页。<bookmark mark='b'/>在这一列上加一棵 B+ 树，"
        "同一个查询，一字未改，只读 85 页，因为优化器现在通过索引找到那些 whale 行。<bookmark mark='c'/>当然是《白鲸》。查询从没提到索引。"
        "这正是 Codd 的要点。",
    # ------------------------------------------------------------------ Algebra
    "Chapter two. Relational algebra.":
        "第二章。关系代数。",
    "Codd gave his model an algebra":
        "Codd 给他的模型配了一套代数：每个运算接受表、返回一张表，所以可以随意组合。这里有两张小表，书和作者。<bookmark mark='a'/>"
        "选择保留满足条件的行：1900 年以前出版的书。<bookmark mark='b'/>投影保留一部分列，并去掉因此可能出现的重复行：作者。<bookmark mark='c'/>"
        "连接把每本书和在共同列上与它一致的每位作者配对：现在每本书都带上了作者的出生年份。<bookmark mark='d'/>还有集合运算，并和差，"
        "作用在形状相同的表上，这里是不在第二张清单里的书，再用重命名让形状对上。就这些。SQL 所问的那类问题，每一个都是这些运算的组合。",
    "Combining operators gives a tree.":
        "把运算组合起来，就得到一棵树。<bookmark mark='a'/>哪些书是作者在四十五岁以前出版的？把书和作者连接，选出出版年份减出生年份小于四十五的行，"
        "再投影出书名。<bookmark mark='b'/>用 SQL 写，读起来几乎像英语，而数据库会把它翻译回这样一棵树。<bookmark mark='c'/>《爱玛》《劝导》"
        "和《尤利西斯》符合条件；《德古拉》不符合：斯托克那时已经五十岁了。<bookmark mark='d'/>Codd 还证明了，这套代数与一种关于元组的逻辑，"
        "即关系演算，表达能力完全相同，而关系演算更接近 SQL 的表述方式。<bookmark mark='e'/>又因为运算服从定律，这棵树可以改写，把选择往下推，"
        "给连接重新排序，而答案不变。在这些改写之中作出选择，就是优化器的工作。",
    # ------------------------------------------------------------------ Normal
    "Chapter three. Dependencies and normal forms.":
        "第三章。依赖与范式。",
    "Tables can be designed badly.":
        "表也可能设计得很糟。这一张记录了学生、他们的课程、每门课的教师，以及教师的办公室。<bookmark mark='a'/>如果 Codd 换了办公室，"
        "就必须改三行，而一次漏掉一行的更新会让他有两个办公室。<bookmark mark='b'/>一门还没有学生的课根本无法记录，因为每一行都需要一个学生。"
        "<bookmark mark='c'/>而当最后一个学生退掉操作系统课时，Ritchie 坐在 w3 房间这个事实也随她一起消失了。<bookmark mark='d'/>"
        "这就是更新异常、插入异常和删除异常，它们只有一个原因：这张表记录了几个彼此独立的事实，而且每个都重复了。",
    "The theory that names the problem is functional dependency.":
        "为这个问题命名的理论是函数依赖。<bookmark mark='a'/>课程决定教师，教师决定办公室：只要两行在左边一致，它们在右边也一致。"
        "<bookmark mark='b'/>Armstrong 的三条公理能推出由这些依赖得出的每一条依赖，而且只推出这些。<bookmark mark='c'/>课程的闭包是课程、"
        "教师和办公室。<bookmark mark='d'/>键是闭包为全部属性的集合：这里是学生和课程合在一起。<bookmark mark='e'/>Boyce–Codd 范式要求"
        "每条依赖的左边都是键。<bookmark mark='f'/>课程决定教师和办公室，可课程不是键，所以这张表不满足范式，而重复正是从这里来的。",
    "The cure is to decompose.":
        "解药是分解。<bookmark mark='a'/>沿着出问题的依赖把表拆开，重复下去，直到每一块都满足范式：教师与办公室；课程与教师；学生与课程。"
        "现在每个事实只存一次。<bookmark mark='b'/>拆分必须是无损的：把这些块连接回来，必须恰好得到原来的行，而追逐法，一种机械的检验，"
        "证实了这一点。<bookmark mark='c'/>一种草率的拆法，学生和课程放一张表，学生、教师和办公室放另一张，通不过检验：把它们连接起来，"
        "会凭空造出从未有过的行。<bookmark mark='d'/>这是有代价的。有时没有任何 Boyce–Codd 分解能让每条依赖都在单张表内检查。"
        "<bookmark mark='e'/>用 Bernstein 的合成法构造的第三范式总能保住它们，代价是一点冗余，这也是大多数设计所作的折中。",
    # ------------------------------------------------------------------ Iterators
    "Chapter four. How a query runs.":
        "第四章。查询是怎样运行的。",
    "A plan is a tree of operators":
        "计划是一棵运算符树，几乎每个数据库都用同一种方式运行它。<bookmark mark='a'/>每个运算符都是一个迭代器，有三个调用：open、next、close。"
        "next 返回一个元组，或者告诉你没有了。<bookmark mark='b'/>根向它的孩子要下一个元组，孩子再向它的孩子要，一直到扫描，扫描从页里读出一行，"
        "往上传。<bookmark mark='c'/>元组一次一个地往上流，所以扫描从不需要存下整张表。<bookmark mark='d'/>有些运算符必须先看完全部输入，"
        "才能产出任何东西：排序、正在建表的哈希连接、聚合。<bookmark mark='e'/>Goetz Graefe 的 Volcano 让这成为标准模型，因为任何运算符"
        "都可以放在任何其他运算符之下。",
    "Here is the Job's plan from our database":
        "这是我们的数据库为任务定的计划，以及它运行时发生了什么。<bookmark mark='a'/>扫描产出了四百六十万个元组。<bookmark mark='b'/>"
        "哈希聚合把它们折叠成五万八千个组，每个不同的词一组。<bookmark mark='c'/>前二十名运算符保留了一个大小为二十的堆。<bookmark mark='d'/>"
        "表只读了一遍，四万六千页；另一个计划，先把词排序再分组，估计要读五倍的页，因而被否决。<bookmark mark='e'/>我们的引擎用 Python 写，"
        "花了七秒；sqlite 用 C 写，两秒。两者的答案一直到最后一个计数都一致。",
    "The first choice is how to reach each table":
        "第一个选择是怎样到达每张表：全部读一遍，还是用索引。这是在语料样本上的 whale 查询，有三种做法。<bookmark mark='a'/>扫描词表，"
        "用嵌套循环连接。<bookmark mark='b'/>扫描再做哈希连接：页数一样，连接更便宜。<bookmark mark='c'/>或者，像优化器选择的那样，在索引里查 whale，"
        "只取出那些行，再把书连接上去：八十五页，而不是一千二百页。它的猜测偏了，以为有十行 whale，实际有八十一行，但选择依然正确。"
        "第7章会展示猜测错得多时会发生什么。",
    # ------------------------------------------------------------------ Joins
    "Chapter five. Joins, page by page.":
        "第五章。连接，一页一页地算。",
    "To compare join algorithms, count what is expensive.":
        "要比较连接算法，就去数那些昂贵的东西。<bookmark mark='a'/>磁盘按整页搬运数据，在第34部分，随机读一页要几毫秒，而处理器处理它只要几微秒。"
        "<bookmark mark='b'/>所以连接的代价是读写的页数，取决于每张表的页数 M 和 N，以及内存的页数 B。这里 R 有四百页，S 有二百页。"
        "<bookmark mark='c'/>最简单的连接把 R 的一块装满内存，留两页做输入和输出，然后读遍 S 找匹配，再换下一块，如此反复。<bookmark mark='d'/>"
        "内存有五页时，那就是一百三十四块，每块都读遍 S：两万七千次读页，只为连接两张总共才六百页的表。",
    "There are four classic ways to join.":
        "经典的连接方法有四种。<bookmark mark='a'/>块嵌套循环，什么都不需要：不要索引，也不要顺序。<bookmark mark='b'/>索引嵌套循环：对 R 的每一行，"
        "到 S 上的索引里查它的键。每次查找花一两页，所以当 R 很小时它最好。<bookmark mark='c'/>排序归并：用第16部分的外部归并排序把两张表都按连接键排好，"
        "再一起走一遍。它的代价是排序的那几趟，而它的输出是有序的，后面的运算符可能正需要。<bookmark mark='d'/>还有哈希连接，最初是为东京的 Grace "
        "数据库机器构建的形式：把两张表都哈希进磁盘上的桶，使匹配的行落在相应的桶里，再在内存里逐对连接这些桶。每一页被读一次、写一次、再读一次："
        "三倍的 M 加 N，只要每个桶都放得进内存。",
    "Formulas like these fill database textbooks.":
        "数据库教科书里满是这样的公式。我们的连接会数下它们碰过的每一页，所以可以在五种内存大小下检验这些公式。<bookmark mark='a'/>块嵌套循环和"
        "排序归并与公式完全吻合，一页不差。<bookmark mark='b'/>索引嵌套循环读得比公式少，因为公式假设每次探查都能找到匹配，而 R 的键里有百分之十三"
        "一个也找不到。<bookmark mark='c'/>哈希连接为最后一页只装了一半的桶付出一点代价，而内存少于四十页时，一个桶就放不下了，真实系统会把它再分区一次。"
        "<bookmark mark='d'/>最重要的是，赢家会变。内存有八十页时，最简单的连接最便宜；只有五页时，哈希便宜十五倍。正确的算法取决于大小，"
        "而只有数据库知道大小。这就是为什么该由它，而不是程序员，来选择。",
    # ------------------------------------------------------------------ Optimizer
    "Chapter six. The optimizer.":
        "第六章。优化器。",
    "Here is a query that joins five tables in a chain":
        "这个查询把五张表连成一条链，a 到 b 到 c 到 d 到 e，大小从五十行到三万行不等，要的是 a 中 id 较小的那些行。<bookmark mark='a'/>"
        "连接可以按任何顺序做。一次连一张表，五张表有一百二十种顺序；允许连接的连接，有一千六百八十种。到了十二张表，真实查询会达到这个数，"
        "就有五亿种顺序、二十八万亿棵树。<bookmark mark='b'/>而每个连接有四种算法，每张表还可能有索引。没人能全部试一遍。<bookmark mark='c'/>"
        "但请看最后一列：表的子集数目增长得慢得多。这就是解法的关键。",
    "Does the order matter?":
        "顺序要紧吗？我们可以给五张表的全部一百二十种左深顺序算出代价，全都用哈希连接。<bookmark mark='a'/>它们算出的计数都一样。<bookmark mark='b'/>"
        "最好的顺序从 a 中通过过滤的十行开始，沿着链往下长，让中间结果保持很小：两千三百页。中位数的顺序要贵二十倍。<bookmark mark='c'/>"
        "最差的顺序从 b 和 d 开始，而没有任何条件连接它们，所以第一个连接是笛卡儿积，六亿对。<bookmark mark='d'/>最好与最差之间相差一万倍。"
        "选择顺序是优化器最重要的决定。",
    "Patricia Selinger's team at IBM found the method in 1979":
        "IBM 的 Patricia Selinger 团队在 1979 年为 System R 找到了方法，此后几乎每个优化器都源于它。<bookmark mark='a'/>从小的表集合往大的做。"
        "对每个集合，只保留恰好连接这些表的最便宜的计划。<bookmark mark='b'/>要为一组表做计划，就拿掉一张表，查出其余表的最佳计划，那已经知道了，"
        "再用每种算法把这张表连回去；保留最好的结果。<bookmark mark='c'/>这是第19部分的动态规划，它之所以成立，是因为一个集合的最佳计划由其各部分的"
        "最佳计划构成。<bookmark mark='d'/>还有一处改进：一个更贵的子计划如果输出是有序的，也许值得保留，因为后面的归并连接或 ORDER BY 能免费得到顺序。"
        "Selinger 称之为有趣的顺序。<bookmark mark='e'/>我们数据库的优化器就是这样做的。它给 395 个计划算了代价，而尝试每种顺序和算法要一千二百个，"
        "并找到了同一个计划：从 a 的十行开始，沿着链连接下去。表再多一些，差距就变得天文数字般巨大。",
    # ------------------------------------------------------------------ Estimation
    "Chapter seven. Guessing sizes.":
        "第七章。猜测大小。",
    "The optimizer's costs depend on how many rows each step produces":
        "优化器的代价取决于每一步产出多少行，而不运行查询，它无从得知。它只能根据统计信息去猜。<bookmark mark='a'/>我们的数据库为每张表记下行数，"
        "为每一列记下不同值的个数，以及最小值和最大值。<bookmark mark='b'/>等值条件被猜测为保留不同值个数分之一的行；范围条件，则是它覆盖的区间所占的比例。"
        "<bookmark mark='c'/>两个条件同时出现时，假定它们相互独立，于是比例相乘。<bookmark mark='d'/>这里有十万个人。一个城市：猜测是五百，"
        "真值 492。一个年龄范围：几乎精确。一个城市加一个年龄，两者确实独立：又对了。<bookmark mark='e'/>但一个城市加它自己所在的国家："
        "猜测是二十五，真值 492。一旦知道了城市，国家就不再提供任何信息，而独立性假设看不出这一点。",
    "Distinct counts assume every value is equally common":
        "不同值的个数隐含着每个值同样常见的假设，而真实数据很少是这样。<bookmark mark='a'/>在小说的一个样本里，有十二万个词，其中一万二千个不同，"
        "对任何一个词的猜测都是十行。<bookmark mark='b'/>whale，八十一。ship，二十六。zeal，一个也没有。<bookmark mark='c'/>而 the："
        "六千七百七十六。词频服从齐普夫定律，我们在第17部分见过，于是这个猜测错了将近七百倍。<bookmark mark='d'/>一个为十行选定的计划，"
        "每行做一次索引探查的嵌套循环，碰上七千行就是一场灾难。<bookmark mark='e'/>所以真实系统会保留直方图，以及每一列最常见值的列表和它们的计数。",
    "In a query with several joins, the errors compound.":
        "在一个有多个连接的查询里，误差会叠加。<bookmark mark='a'/>每个连接的输出，都是由它输入的估计值乘上一个猜测的比例得来的，所以误差相乘。"
        "我们的链式查询的猜测一路漂移：猜四百行，来了 376 行，然后是 343 行，到最后，猜三万九千行，实际两万行。<bookmark mark='b'/>"
        "Ioannidis 和 Christodoulakis 在 1991 年证明，这样的误差可以随连接数目呈指数增长。<bookmark mark='c'/>而当 Viktor Leis 和同事在 2015 年"
        "用真实数据测试真实的优化器时，他们在每一个系统里都发现了错一万倍乃至更多的估计。<bookmark mark='d'/>救了我们的是：计划只需要好，不需要完美，"
        "而两倍的误差很少改变选择。<bookmark mark='e'/>当它确实改变选择时，如今的系统会在查询中途重新优化，或者对数据抽样，或者从经验中学习估计，"
        "那正是前沿所在。",
    # ------------------------------------------------------------------ Indexes
    "Chapter eight. Indexes.":
        "第八章。索引。",
    "The index nearly every database uses is the B-tree":
        "几乎每个数据库都在用的索引，是 Rudolf Bayer 和 Edward McCreight 在 1972 年提出的 B 树，用的是称为 B+ 树的变体。这里我们把《白鲸》里的"
        "十二个词插入一棵很小的树，每个节点最多放三个键。<bookmark mark='a'/>前三个按顺序进了一个叶子。<bookmark mark='b'/>第四个让它溢出。"
        "叶子一分为二，右半部分第一个键的一份拷贝升到一个新的根里，作为分隔符：小的键在左，其余在右。<bookmark mark='c'/>插入更多，叶子分裂更多，"
        "每次分裂都给根添一个分隔符。<bookmark mark='d'/>当根本身满了，它也分裂，上面出现一个新的根。这是树长高的唯一方式，所以每个叶子总在同一深度，"
        "树总是平衡的。<bookmark mark='e'/>查找时，从根开始，顺着分隔符往下走，每层一个节点。<bookmark mark='f'/>而所有的键都在叶子里，按顺序链接，"
        "所以范围查询就是找到它的第一个键，再沿着叶子走下去。",
    "In a real database each node is a page of the disk.":
        "在真实的数据库里，每个节点是磁盘上的一页。<bookmark mark='a'/>一个四千字节的页大约能放四百个键和指针，所以每一层都让可达的键数乘以四百。"
        "<bookmark mark='b'/>一千个键需要两层，一百万个三层，十亿个四层，一万亿个五层。顶上几层小到可以一直留在内存里，所以找任何一个键大约只要读一次磁盘。"
        "<bookmark mark='c'/>我们数据库在任务的词列上建的索引，覆盖四百六十万行、五万八千个不同的词，树只有两层高。<bookmark mark='d'/>第17部分的"
        "二叉搜索树至少要十六层深，而在磁盘上，每一层就是一次寻道。<bookmark mark='e'/>代价在写入时付出：每次插入都可能让节点分裂，"
        "而一张有五个索引的表，每插入一行就要写六次。",
    "Finding keys in the index is only half of the work":
        "在索引里找到键只是一半的工作：行本身还得取出来。<bookmark mark='a'/>看从 whale 到 whales 的范围：任务的四百六十万行中的一千七百行。"
        "<bookmark mark='b'/>词表是按书的顺序存放的，所以这些行是分散的，取出它们要碰 966 个不同的页，每两行就超过一页。<bookmark mark='c'/>"
        "如果表按词排序存放，也就是在这个键上聚簇，同样的行会挤在十八页上，少了五十倍。<bookmark mark='d'/>一张表只能有一种顺序，所以只能在一个键上聚簇，"
        "而优化器在估计使用索引的代价时会把这一点算进去。<bookmark mark='e'/>还有别的索引做别的事：哈希索引只管等值，位图索引用于分析，第34部分的 "
        "LSM 树用于大量写入，倒排索引用于文本。<bookmark mark='f'/>而一个包含查询所需全部列的索引，回答查询时根本不用读表。",
    # ------------------------------------------------------------------ Txn
    "Chapter nine. Transactions.":
        "第九章。事务。",
    "Now the second machine inside a database.":
        "现在来看数据库里的第二台机器。从 Ana 的账户转一百给 Ben：两次更新，包在一个事务里。<bookmark mark='a'/>它必须是原子的：如果机器在两次更新之间"
        "崩溃，钱不能从一个账户消失却没有到达另一个。<bookmark mark='b'/>每个事务单独运行时，都保持数据的一致：这里，总额不变。<bookmark mark='c'/>"
        "它必须是隔离的：成千上万的事务同时运行时，每一个都必须表现得像是独自运行。<bookmark mark='d'/>它还必须是持久的：一旦提交返回，"
        "这笔转账就能挺过任何崩溃。<bookmark mark='e'/>Jim Gray 阐明了这些想法；Härder 和 Reuter 用首字母给它们起名为 ACID。原子性和持久性"
        "在第十三章讲。隔离性占接下来的四章。",
    "What does it mean for interleaved transactions to be correct?":
        "交错执行的事务，怎样才算正确？调度就是它们各步发生的顺序。<bookmark mark='a'/>这里两个事务各自读 x，再写回去，加上一点：两笔存款。"
        "两者都读到旧余额；两者都写；第二次写覆盖了第一次，一笔存款丢了。<bookmark mark='b'/>如果两步来自不同的事务、涉及同一项、且至少有一步是写，"
        "它们就冲突；这时它们的顺序就要紧了。从先发生的那个事务画一条箭头指向后发生的那个。<bookmark mark='c'/>这里 T1 在 T2 写 x 之前读了 x，"
        "T2 又在 T1 写 x 之前读了 x：箭头双向，构成一个环。没有任何串行顺序与它等价。<bookmark mark='d'/>这是另一种交错，两个事务涉及 x 和 y。"
        "每个冲突都是 T1 在先，所以图只有一条箭头，这个调度等价于先运行 T1，再运行 T2。<bookmark mark='e'/>这就是 Eswaran、Gray、Lorie 和 "
        "Traiger 在 1976 年的定理：一个调度是冲突可串行化的，当且仅当它的图没有环。",
    "There is a wider definition.":
        "还有一个更宽的定义。<bookmark mark='a'/>在这个调度里，T2 和 T3 不读就写 x，叫盲写，冲突图有一个环。<bookmark mark='b'/>可 T1 读到的值，"
        "正是三者按顺序运行时它会读到的，最后一次写是 T3 的，也与那个顺序一致。这个调度是视图可串行化的：没有人能分辨出差别。<bookmark mark='c'/>"
        "但检验视图可串行化是 NP 完全的，Christos Papadimitriou 在 1979 年证明了这一点，而检查环只要线性时间。<bookmark mark='d'/>我们的检查器"
        "枚举了三个小事务的全部九十种交错。其中十种是冲突可串行化的，而这里也没有别的视图可串行化的。<bookmark mark='e'/>所以数据库以冲突可串行化为目标，"
        "而且必须在运行中实现它，每一步来了就要决定，不知道接下来会发生什么。",
    # ------------------------------------------------------------------ Locking
    "Chapter ten. Two-phase locking.":
        "第十章。两阶段锁。",
    "The classic answer is locking.":
        "经典的答案是锁。<bookmark mark='a'/>读一项之前，事务对它加共享锁；写之前，加排他锁。许多读者可以共享，但一个写者排斥所有人，"
        "冲突的请求必须等待。<bookmark mark='b'/>光有锁还不够。让锁起作用的规则是两阶段锁：事务可以先获得锁，再释放锁，但第一次释放之后就再也不能获得新锁。"
        "它持有的锁先增长，到达顶峰，再收缩。<bookmark mark='c'/>这就是它足够的原因。如果在冲突图里 T i 排在 T j 之前，那么 T j 拿到了一把 T i "
        "释放的锁，所以 T i 先过了它的顶峰，也就是它的锁点。<bookmark mark='d'/>图里的一个环会让某个锁点排在它自己之前，这不可能。所以两阶段锁允许的"
        "每个调度都是可串行化的，等价于按锁点的顺序运行这些事务。<bookmark mark='e'/>实践中锁一直持有到提交，即严格两阶段锁，这样就没人会读到一个"
        "可能还会被回滚的值。<bookmark mark='f'/>还要选择锁什么，行、页还是整张表，以及怎样锁住范围，使得新的一行不能出现在别人查询的中途。",
    "Locking has a price.":
        "锁是有代价的。<bookmark mark='a'/>T1 读 A，将写 B；T2 读 B，将写 A。<bookmark mark='b'/>让它们交错运行。各自拿到共享锁。然后 T1 要 B，"
        "B 在 T2 手里，于是等待；T2 要 A，A 在 T1 手里，于是也等待。<bookmark mark='c'/>彼此等待对方，将永远等下去：这是死锁，就是第33部分在"
        "哲学家就餐问题里遇到的等待图中的环。<bookmark mark='d'/>数据库不靠小心安排加锁顺序来防止它，因为事务是用户写的。它找出环，中止一个事务，"
        "让它释放锁。我们的调度器中止了 T2，T1 完成了。T2 只需重新运行一次。",
    "There are two families of remedy.":
        "补救办法有两大类。<bookmark mark='a'/>检测：让事务等待，同时寻找环。<bookmark mark='b'/>预防：利用年龄。在等待-死亡中，老事务可以等年轻事务，"
        "而年轻事务若去要老事务的锁，就当场被中止。<bookmark mark='c'/>在伤害-等待中，正好反过来：老事务中止持锁的年轻事务，而年轻事务等待。"
        "<bookmark mark='d'/>无论哪种，等待都只朝年龄的一个方向，所以不会形成环；而重启的事务保留原来的年龄，所以它终将成为最老的而胜出。"
        "<bookmark mark='e'/>我们在每种策略下运行了四百组随机的四事务组合。每个产生的调度都通过了可串行化检查。检测法找到 342 个死锁，只中止了这些；"
        "预防法从不死锁，却中止了两倍多的事务，其中许多本来永远不会死锁。这就是大多数系统采用检测的原因。",
    # ------------------------------------------------------------------ Mvcc
    "Chapter eleven. Optimism and snapshots.":
        "第十一章。乐观与快照。",
    "Locking is pessimistic":
        "锁是悲观的：它假定会有冲突，让事务等待。<bookmark mark='a'/>H. T. Kung 和 John Robinson 在 1981 年提出了相反的做法。让每个事务在私有副本上"
        "自由运行，只在最后检查：在此期间提交的事务，有没有写过我读过的东西？没有，就安装我的写；有，就从头再来。<bookmark mark='b'/>没人等待，"
        "也没有死锁。冲突少时这很快；冲突多时，工作一遍又一遍地被扔掉。<bookmark mark='c'/>第三种方法在每个事务开始时给它一个时间戳，"
        "拒绝任何来得太晚、无法放进这个顺序的读或写。<bookmark mark='d'/>三种方法都产生可串行化的调度。它们的区别在于谁等待，谁重来。",
    "What most databases actually do today is keep the old versions.":
        "如今大多数数据库实际的做法，是保留旧版本。<bookmark mark='a'/>每次写都为该项创建一个新版本，盖上它的事务提交的时间，旧版本仍然保留。"
        "<bookmark mark='b'/>一个在时刻九开始的事务，读到的是九之前提交的最新版本，这里是二十五，不管此后又有多少次写。<bookmark mark='c'/>"
        "它看到的是整个数据库在它开始时的一致快照。这就是多版本并发控制，出自 David Reed 1978 年的博士论文。<bookmark mark='d'/>读者从不等待写者，"
        "写者也从不等待读者。<bookmark mark='e'/>只有写同一项的两个写者会相撞，先提交者胜。<bookmark mark='f'/>这就是快照隔离。你向 Oracle 要"
        "可串行化时它给的就是这个，PostgreSQL 在可重复读级别给的也是这个。它感觉上是可串行化的。其实不是。",
    "Here is the classic counterexample.":
        "这是经典的反例。医院要求至少有一位医生值班。Alice 和 Bob 都在值班，两人都觉得不舒服。<bookmark mark='a'/>每人运行同一个事务："
        "数一数值班的医生，如果有两位，就把自己撤下。<bookmark mark='b'/>在快照隔离下，两人从同一个快照开始，都数到两位，于是 Alice 撤下了自己，"
        "Bob 也撤下了自己。<bookmark mark='c'/>我们的数据库在每个隔离级别下运行，给出了结果。在读已提交和快照隔离下，两者都提交了，没有人值班。"
        "<bookmark mark='d'/>两个事务写的是不同的行，所以先提交者规则从未触发。可在任何串行顺序里，第二个人都会数到一位而留下。这种异常叫写偏斜。"
        "在可串行化级别下，用两阶段锁，其中一个被中止，规则得以保持。",
    "Can snapshots be made serializable without giving up their speed?":
        "能不能让快照变得可串行化，而又不放弃它的速度？<bookmark mark='a'/>看看发生了什么。T1 读了 Bob 的行，随后 T2 覆盖了它：一条从 T1 指向 T2 "
        "的箭头，叫读写反依赖。T2 读了 Alice 的行，T1 覆盖了它：一条箭头指回来。一个环。<bookmark mark='b'/>Alan Fekete 和同事在 2005 年证明，"
        "快照隔离的每一种异常，都包含一个有这样一条箭头进来、另一条出去的事务。<bookmark mark='c'/>2008 年，Michael Cahill 把它变成了一个算法："
        "在事务运行时跟踪读写箭头，任何事务一旦成为这样的枢纽就中止它。<bookmark mark='d'/>我们的数据库实现了它。T1 被中止，Alice 继续值班，"
        "而读者仍然从不等待。<bookmark mark='e'/>PostgreSQL 自 2011 年起就用这种方法实现它的可串行化级别。代价是偶尔有一次并非严格必要的中止。",
    # ------------------------------------------------------------------ Isolation
    "Chapter twelve. Isolation levels.":
        "第十二章。隔离级别。",
    "SQL lets each transaction choose how much isolation it gets.":
        "SQL 让每个事务选择自己要多少隔离。<bookmark mark='a'/>我们的数据库实现了六个级别，我们把五种经典异常各写成一个小程序和一种交错，"
        "在每个级别下运行，记录异常是否发生。<bookmark mark='b'/>脏读看到了一个后来被回滚的写。不可重复读两次读同一项，得到两个值。丢失更新我们见过了。"
        "幻读是在两次计数之间冒出来的一行。写偏斜就是那两位医生。<bookmark mark='c'/>读未提交什么都允许。读已提交是 PostgreSQL、Oracle 和 "
        "SQL Server 的默认级别，只阻止脏读。可重复读给读过的东西加锁，阻止了幻读以外的一切。快照隔离阻止了幻读，却没阻止写偏斜：两个弱于可串行化的级别"
        "在不同的地方失败，所以谁也不比谁强。<bookmark mark='d'/>只有可串行化的级别，无论靠锁还是靠 SSI，阻止了全部五种。",
    "The standard's definitions turned out to be a problem.":
        "标准里的定义后来成了问题。<bookmark mark='a'/>SQL-92 用每个级别所禁止的现象来定义它，用英语描述。<bookmark mark='b'/>1995 年，Hal Berenson、"
        "Phil Bernstein、Jim Gray 和同事指出，这些措辞含糊不清，漏掉了丢失更新和写偏斜这样的异常，而且已经在产品里出现的快照隔离，"
        "放不进任何一个级别。<bookmark mark='c'/>Atul Adya 1999 年的博士论文纠正了这一点。画一个图，节点是已提交的事务，边是它们之间的依赖："
        "谁读了谁的写，谁覆盖了谁的写，谁覆盖了别人读过的东西。<bookmark mark='d'/>每个级别禁止某一类环。可串行化全部禁止；快照隔离允许含两条连续反依赖的环，"
        "也就是写偏斜。<bookmark mark='e'/>这些定义不提锁或版本，所以适用于任何实现，也可以事后在实际发生的历史上检查。<bookmark mark='f'/>"
        "这正是 Elle 这个工具所做的，用它测试真实的数据库，发现了许多没有兑现其承诺级别的系统。",
    # ------------------------------------------------------------------ Aries
    "Chapter thirteen. Recovery.":
        "第十三章。恢复。",
    "Part 34 made a file system survive crashes with a journal.":
        "第34部分用日志让文件系统挺过崩溃。数据库面对同样的问题，要求更严，而标准答案是 ARIES，由 IBM 的 C. Mohan 和同事在 1992 年提出。"
        "<bookmark mark='a'/>页在内存的缓冲区里被修改，缓冲区想什么时候写回就什么时候写回。ARIES 允许它窃取：把一个未提交事务改过的页写到磁盘。"
        "所以崩溃之后，磁盘上可能有必须撤销的修改。<bookmark mark='b'/>它还允许不强制：提交不等数据页写盘。所以磁盘上可能缺少已提交的修改，"
        "必须重做。<bookmark mark='c'/>两者之所以安全，靠的是一条规则，预写日志：每个修改先写进一个只追加的日志，一个页只有在描述它的日志记录写盘之后"
        "才能写盘。事务的提交记录写到磁盘上，它就提交了。<bookmark mark='d'/>每条日志记录包含它的序号、所属事务、页、修改前后的值，以及指向该事务"
        "上一条记录的指针。每个页则记下最后一个施加于它的修改的序号。",
    "Here is a crash, from our implementation.":
        "这是我们的实现里的一次崩溃。<bookmark mark='a'/>三个事务修改了四个页。到达磁盘的日志有十二条记录：T3 对页 0 做了三次更新，提交并结束；"
        "T2 更新页 1 三次并提交；T1 更新了页 3、页 2、又是页 3，还没有提交。<bookmark mark='b'/>然后断电了。缓冲池没了；磁盘上是碰巧写下去的那些页。"
        "<bookmark mark='c'/>页 0 的值是 72，来自 T3 的第一次更新：虽然 T3 已经提交，它的后两次更新却从未到达磁盘。<bookmark mark='d'/>"
        "而页 3 装着 T1 的第一个修改，尽管 T1 从未提交。正确的状态在最右一列：每个已提交的修改都在，T1 的一个也没有。",
    "Recovery runs in three passes.":
        "恢复分三趟进行。<bookmark mark='a'/>分析趟正向读日志，重建内存里原有的东西：哪些事务还活跃，这里只有 T1，即失败者；哪些页可能是脏的，"
        "这告诉重做从哪里开始。<bookmark mark='b'/>重做趟再次正向读，重演历史：它重新施加每一个记录下的更新，包括失败者的，除非页自己的序号表明这个修改"
        "已经到达磁盘。四个更新被重做，五个被跳过。现在各页恰好回到崩溃那一刻的样子。<bookmark mark='c'/>然后撤销趟顺着指针反向走过失败者的记录，"
        "11，然后 5，然后 1，恢复修改前的值。<bookmark mark='d'/>每次撤销本身也记进日志，作为一条补偿记录，说明撤销应当从哪里继续。如果机器在恢复中"
        "崩溃，下一次恢复会重做这些记录，而绝不会把同一个修改撤销两次。<bookmark mark='e'/>结果恰好是已提交的状态。",
    "One example proves little, so we crash it on purpose.":
        "一个例子说明不了多少，所以我们故意让它崩溃。<bookmark mark='a'/>五百个随机工作负载，每个都在随机时刻被一次崩溃打断，然后恢复："
        "每一个都恰好回到已提交的状态。<bookmark mark='b'/>然后同样的五百个，在撤销进行到一半时再次崩溃，第二次恢复：五百个全部正确。"
        "<bookmark mark='c'/>在真实系统里，检查点限定了工作量：分析趟要重建的那些表会不时写进日志，分析从那里开始，而不必从时间的起点开始。"
        "<bookmark mark='d'/>ARIES 的思想，预写日志、重演历史、记入日志的撤销，存在于 DB2、SQL Server 和许多其他系统中。PostgreSQL 只靠重做就够了，"
        "因为它的旧行版本留在表里，而一个从未提交的事务写下的版本，干脆就是不可见的。",
    # ------------------------------------------------------------------ Columns
    "Chapter fourteen. Column stores.":
        "第十四章。列存储。",
    "Everything so far has stored a table row by row":
        "到目前为止，表都是一行一行存的，一行的所有属性放在同一页上。<bookmark mark='a'/>这适合事务，事务取出或修改整行：一个订单，一个账户。"
        "<bookmark mark='b'/>但把表侧过来，把每一列存在它自己的页上。<bookmark mark='c'/>一个分析查询，对通过另一列检验的行把某一列加起来，"
        "要碰的是几百万行的两个属性。<bookmark mark='d'/>行存储为了拿到两列，必须把全部十六列都搬过整个存储层次。<bookmark mark='e'/>"
        "列存储只读那两列，每列是一个连续的数组：八分之一的字节。",
    "We measured this, on a million rows of sixteen columns":
        "我们测量了这一点，在一百万行、十六列上：对另一列小于一百的行，把某一列加起来。<bookmark mark='a'/>一次处理一个元组，就像解释器运行迭代器模型那样，"
        "要七十四毫秒。<bookmark mark='b'/>每次操作处理整个数组的值，这叫向量化执行，在行布局上：十四毫秒，因为循环紧凑，每次调用的开销每一千个值才付一次，"
        "而不是每行一次。<bookmark mark='c'/>在列布局上向量化：四毫秒，因为它搬的是十六兆字节，而不是一百二十八兆。<bookmark mark='d'/>"
        "另一个现代答案是把每个查询编译成机器码，像 HyPer 那样：第13部分的编译器，为每个查询调用一次。",
    "Storing columns apart has a second payoff.":
        "把列分开存，还有第二个好处。<bookmark mark='a'/>任务的词表为每个词记下它来自哪本书，而行是按书的顺序排的，所以这一列是三十段长长的连续值。"
        "按段存储，四百六十万个值、三十七兆字节，变成了四百八十字节。<bookmark mark='b'/>词这一列有五万八千个不同值，所以每个都可以换成指向字典的"
        "十六位编码，二十四兆字节变成不到十兆。<bookmark mark='c'/>一列装的是同一种类型的值，常常有序，常常重复，所以它的熵远低于一行混杂的字段。"
        "<bookmark mark='d'/>更好的是，运算符可以直接在压缩形式上工作：一段的和就是它的值乘以它的长度。<bookmark mark='e'/>Michael Stonebraker 的 "
        "C-Store 在 2005 年展示了这一切。如今几乎每个分析系统都按列存储：Parquet 文件、BigQuery、Snowflake、ClickHouse，还有 DuckDB，"
        "它像 sqlite 一样在程序内部运行。",
    # ------------------------------------------------------------------ OurDb
    "Chapter fifteen. Our database runs the Job.":
        "第十五章。我们的数据库运行任务。",
    "Back to the Job. Our database considered two ways to group the words.":
        "回到任务。我们的数据库考虑了两种给词分组的方法。<bookmark mark='a'/>哈希聚合：维护一个计数的哈希表，每个不同的词一项。五万八千项放得进内存，"
        "所以表只读一遍：四万六千页。<bookmark mark='b'/>排序聚合：把全部四百六十万行按词排序，让相同的词相邻，再数出每段。这些行放不进内存，"
        "所以排序要把有序段写到磁盘再归并：五倍的页流量。<bookmark mark='c'/>所以它选了哈希。第16部分给词排了序，第17部分用哈希表取代了排序，"
        "快了六倍。优化器根据它的代价模型作出了同样的决定，没有人告诉它。",
    "We check our database against sqlite":
        "我们拿 sqlite 来核对我们的数据库，它是世界上部署最广的数据库，装在每一部手机和每一个浏览器里。<bookmark mark='a'/>它的计划：扫描词表，"
        "在一棵临时 B 树里分组，换个名字的排序。<bookmark mark='b'/>我们的引擎用 Python 写，要七秒。sqlite 用 C 写，要两秒多一点。"
        "<bookmark mark='c'/>给 sqlite 在词列上建一个索引，它就自己换了计划：索引里的词已经有序，所以它只读索引，数出每段，四分之一秒。"
        "查询没有改动。<bookmark mark='d'/>它们每一个都给出与第17部分手写程序相同的二十个词和相同的计数。",
    "The ledger gets row thirteen.":
        "账本添上第十三行。<bookmark mark='a'/>一行 SQL，由 sqlite 在这台机器上两秒多一点答完，而我们从没说过怎么做。<bookmark mark='b'/>"
        "这比第24部分精心打造的 C 程序慢大约三十倍，而那个程序花了整整一个部分来写。<bookmark mark='c'/>有了索引，是四分之一秒。而且同一个数据库"
        "回答 whale 的问题，或者任何别的问题，只要再写一行，不用写新程序。用一些速度换来永远不必说怎么做，这就是 Codd 的交易，而世界接受了它。",
    "Not every store is relational.":
        "并不是每种存储都是关系型的。<bookmark mark='a'/>键值存储，比如亚马逊的 Dynamo，为了规模放弃了查询：按键取和放，别的什么都没有。"
        "<bookmark mark='b'/>文档存储保存嵌套的记录。<bookmark mark='c'/>图数据库按路径查询。<bookmark mark='d'/>而分布式 SQL 系统，"
        "比如谷歌的 Spanner，让事务跨越许多机器，第39部分会讲到。<bookmark mark='e'/>每一种新类型都是从为了速度或规模而抛开 Codd 的模型开始的，"
        "而其中大多数后来又把 SQL 和事务加了回去。Michael Stonebraker 和 Andy Pavlo 在 2024 年回顾了这五十年，他们的标题说明了一切："
        "转了一圈，又回来了。",
    # ------------------------------------------------------------------ Frontier
    "Chapter sixteen. Frontier: joins, guesses, and guarantees.":
        "第十六章。前沿：连接、猜测与保证。",
    "Everything in this part's optimizer joins two tables at a time.":
        "这一部分的优化器，每次都只连接两张表。这里有一个查询，可以证明这种想法是错的。<bookmark mark='a'/>把一张边表与它自己连接三次，"
        "找出图中的三角形：a 与 b 相连，b 与 c 相连，c 又连回 a。<bookmark mark='b'/>任何由两两连接构成的计划，都必须先连接三者中的两个，"
        "而这会产出所有长度为二的路径。在有几个枢纽的图里，一个有 d 条边的节点会产生大约 d 的平方除以二条这样的路径，而几乎没有一条能闭合成三角形。"
        "<bookmark mark='c'/>在我们的图上，四千五百条边产生了一百多万条路径，只为找到四百三十二个三角形。<bookmark mark='d'/>另一种连接一次绑定一个变量："
        "对每条边，求它两端邻居列表的交集。一万步，而不是一百万步。",
    "How large can the answer to a join be?":
        "连接的答案最多能有多大？<bookmark mark='a'/>2008 年，Albert Atserias、Martin Grohe 和 Dániel Marx 对任何连接查询都给出了确切的答案："
        "各表大小的乘积，每个的指数是一个小线性规划给出的权重，即分数边覆盖。<bookmark mark='b'/>对三角形，每张表的权重是二分之一，上界是 N 的二分之三次方："
        "四千五百条边，最多只能有三十万个三角形。<bookmark mark='c'/>但一个由二元连接构成的计划，在这样的输入上可能花正比于 N 平方的时间，"
        "比最大可能的答案还多。<bookmark mark='d'/>2012 年，Hung Ngo 和同事找到了运行时间从不超过这个上界的连接算法，而 Todd Veldhuizen 的跳蛙"
        "字典树连接是其中实用的一种。它们被称为最坏情况最优连接。<bookmark mark='e'/>它们现在出现在商业和研究系统中，开放的问题是何时该用它们代替普通连接，"
        "以及怎样估计它们的代价。",
    "The second frontier is estimation.":
        "第二个前沿是估计。<bookmark mark='a'/>我们看到了独立性假设失败得有多严重。<bookmark mark='b'/>一条研究路线训练模型，用数据本身或已经运行过的查询，"
        "去预测结果的大小，捕捉直方图漏掉的相关性。<bookmark mark='c'/>另一条直接学习计划。2019 年的 Neo 用一个从经验中训练出来的神经网络取代了优化器。"
        "两年后的 Bao 更谦虚：它保留经典优化器，只逐个查询地学习该给它什么提示。<bookmark mark='d'/>难点在于信任。模型可能以谁都没预料到的方式出错，"
        "而一个查询突然从一秒变成一小时，对用户来说比一个一直都有点慢的查询更糟。<bookmark mark='e'/>目标是带保证的学习：从不比经典方法差很多，"
        "常常好得多。",
    "The third frontier is checking.":
        "第三个前沿是检查。<bookmark mark='a'/>我们怎么知道数据库兑现了它承诺的隔离？同时对它运行许多事务，记录每个读了什么、写了什么，再检查这段历史。"
        "<bookmark mark='b'/>一般来说这很难：判定一段历史是否可串行化是 NP 完全的，2019 年又证明了判定快照隔离也是，尽管读已提交很容易。"
        "<bookmark mark='c'/>出路是把测试设计成每次读都能显示它看到的是哪次写，比如向列表追加、再读整个列表。这样就能直接构造第十二章的依赖图，"
        "再在其中找环。<bookmark mark='d'/>Elle 正是这样做的，Cobra 则用一个约束求解器；两者能检查数以百万计的操作，并在许多已发布的数据库里"
        "发现了真实的异常。<bookmark mark='e'/>更远处是证明：经过验证的 SQL 语义和经过验证的改写，尽管一般来说，判定两个 SQL 查询是否等价是不可判定的，"
        "它是第25部分停机问题的近亲。",
    "Six problems at the frontier.":
        "前沿上的六个问题。<bookmark mark='a'/>有可证误差界的大小估计，即使对有许多连接的查询也一样。<bookmark mark='b'/>能在一个计划里组合普通连接"
        "和最坏情况最优连接、并正确估计两者代价的优化器。<bookmark mark='c'/>保证永远不会让查询变慢的学习型优化器。<bookmark mark='d'/>跨越大洲的"
        "可串行化事务，只付快照隔离的代价。<bookmark mark='e'/>在任何历史上高效检查隔离级别，而不只是在为检查而设计的历史上。<bookmark mark='f'/>"
        "还有自己驾驶自己的数据库，自己选择和改变自己的索引、布局和设置。这一部分末尾的研究问题问的是一件小而尖锐的事：一个可串行化的快照调度器，"
        "最少可以只中止多少次？",
    # ------------------------------------------------------------------ Outro
    "What we built in this part.":
        "这一部分我们搭建了什么。一个关系数据库：表上的 Codd 代数，好的设计的理论，一个 SQL 解析器，迭代器，四种页数与公式吻合的连接算法，"
        "以及 Selinger 的优化器，它搜索子集而不是顺序，还有它所依赖的统计信息及其失效的方式。B+ 树。然后是事务：可串行化及其图，两阶段锁与死锁，"
        "快照与写偏斜，隔离级别，以及从五百次崩溃中恢复的 ARIES。列存储，以及成为一行 SQL 的任务。",
    "Where this comes back.":
        "它们会在哪里再出现。第39部分把事务扩展到多台机器上，用两阶段提交和 Spanner 的时钟。第43部分在数据库之上构建服务，用幂等请求和 saga "
        "代替分布式事务。第46部分把预写日志变成一条供其他系统跟随的流，并在列存储上建数据仓库。第47部分把倒排索引扩展到整个网络。"
        "第48部分则在数据库前面放上分片、副本和缓存。",
    "In practice. Start with PostgreSQL":
        "在实践中。从 PostgreSQL 开始；在程序内部用 SQLite，在单机上做分析用 DuckDB。查询慢时，运行 EXPLAIN ANALYZE，比较估计的行数和实际的行数："
        "差距大，说明统计信息过时了，或者列之间有相关性。为查询用来过滤、连接和排序的列建索引，并记住每个索引都会拖慢每一次写。了解你的隔离级别，"
        "通常是读已提交；当一个不变式跨越多行时，比如值班的医生，就用可串行化，并在中止时重试。还有，先规范化；只有在测量出原因之后才去反规范化。",
    "Six problems, with full solutions in the part's notes.":
        "六道习题，完整解答在这一部分的笔记里。任何一道都可以暂停来看。第五道是动手题：给我们的数据库加上直方图，看最常见那个词的估计变得正确。"
        "最后一道标着星号，是研究问题：可串行化快照隔离的中止，有多少是真正必要的？任何只看得见读写冲突的调度器，最少能只中止多少次？",
    "Next time, Part 36: Networks, moving bits.":
        "下一次，第36部分：网络，搬运比特。电话网为每一通电话保留一条线路；Paul Baran 和 Donald Davies 提出把消息切成分组，让它们自己找路。"
        "我们会推导出互联网每一层的极限，从香农容量到 ALOHA 的二 e 分之一，并在我们自己的网络上路由分组。第36部分，网络。",
    "The books and papers this part follows are on screen and in the notes.":
        "这一部分所依据的书和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
