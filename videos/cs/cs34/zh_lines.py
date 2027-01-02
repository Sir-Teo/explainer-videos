"""Chinese narration for cs34: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第34部分：存储"

CHAPTERS = {
    "Hook": "一次追加，三次写",
    "Persist": "1. 持久性",
    "Disks": "2. 磁盘",
    "Flash": "3. 闪存",
    "Files": "4. 文件与目录",
    "SimpleFS": "5. 一个简单的文件系统",
    "Locality": "6. 局部性",
    "Crash": "7. 崩溃一致性",
    "Journal": "8. 日志",
    "Lfs": "9. 日志结构文件系统",
    "Cow": "10. 写时复制与校验和",
    "Raid": "11. RAID",
    "Field": "12. 真实世界中的磁盘",
    "Fsync": "13. fsync，以及应用程序必须做什么",
    "Lsm": "14. LSM 树",
    "PebbleDisk": "15. PebbleOS 有了磁盘",
    "Frontier": "16. 前沿：可以信赖的存储",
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
    "Now at scale: two hundred thousand puts over a hundred thousand keys, a memtable of a thousand, size ratio ten.":
        "现在放大规模：二十万次 put，落在十万个键上，内存表一千条，大小比为十。<bookmark mark='a'/>有三种代价。每写入一字节，磁盘要写多少字节？每次查找要读多少个段？每个有效键存了多少条目？<bookmark mark='b'/>分层合并每个条目写大约十二次，分级合并大约两次。但分级合并留下十九个段，没有过滤器时，查一个不存在的键要把它们全读一遍。<bookmark mark='c'/>每键十位的布隆过滤器让两者的这项代价都几乎降到零。<bookmark mark='d'/>B 树为了改一条一百字节的记录，要写整整一个四千字节的页。那是四十倍，只有当树的很大一部分放得进内存时才会少一些。<bookmark mark='e'/>没有哪种设计能在三项上同时取胜。阿塔纳苏利斯和同事们把这称为 RUM 猜想。调校一棵 LSM 树，就是在那个三角形里选一个点。",
    # ------------------------------------------------------------------ the opening
    "In practice, use ext4 or XFS, or ZFS or btrfs if you need checksums and snapshots. To replace a file safely: write a new one, fsync it, rename it over the old, and fsync the directory. If fsync ever fails, treat the data as lost. Leave flash some spare room, and keep TRIM on. Protect large disks with RAID 6 or mirrors, and scrub them. RAID is no backup: it faithfully copies your mistakes. And pick an LSM engine for write-heavy data, a B-tree for read-heavy.":
        "实践中，用 ext4 或 XFS，需要校验和与快照就用 ZFS 或 btrfs。要安全地替换一个文件：写一个新文件，fsync 它，重命名盖过旧文件，再 fsync 目录。fsync 一旦失败，就当数据已经丢了。给闪存留些空余，开着 TRIM。用 RAID 6 或镜像保护大容量磁盘，并定期擦洗。RAID 不是备份：它会忠实地复制你的错误。写多的数据选 LSM 引擎，读多的选 B 树。",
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
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "You could walk every receipt to the filing cabinet as soon as you get it.":
        "每拿到一张收据，你都可以马上走到文件柜前把它归档。<bookmark mark='a'/>一天四十趟。<bookmark mark='b'/>或者先扔进托盘。托盘满了，排一次序，一趟全部归档。<bookmark mark='c'/>这样少走很多路。可现在有人来要一张收据时，就有两个地方要找了。",
    # ------------------------------------------------------------------ the opening
    "Somebody asks if you've posted their letter, and you say yes.":
        "有人问你信寄了没有，你说寄了。<bookmark mark='a'/>它在门厅的桌上。或者在大衣口袋里。或者在街角的红色邮筒里，等着邮车。<bookmark mark='b'/>对某个人来说，每一种都算“寄了”。<bookmark mark='c'/>当程序说它已经保存了你的工作，它指的是哪一种？",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "You want to rearrange every spice jar, but you might be called away at any moment.":
        "你想把每个调料瓶重新摆一遍，可随时都可能被叫走。<bookmark mark='a'/>于是你先写下每样东西要放到哪里，签上名。然后才动手。<bookmark mark='b'/>如果签名之前你就不见了，把纸条扔掉就行。什么都还没动。<bookmark mark='c'/>如果签名之后你不见了，谁都可以拿起纸条，把活干完。",
    # ------------------------------------------------------------------ the opening
    "At a small hotel, the clerk writes a new guest in the book, then marks the room as taken on a board.":
        "在一家小旅馆，前台先把新客人写进登记簿，再到一块板上把房间标成已住。<bookmark mark='a'/>今晚，电话正好在中间响了。<bookmark mark='b'/>板上还写着十二号房空着，于是下一位客人也拿到了它的钥匙。<bookmark mark='c'/>只是有人被打断了而已。第二天早上，旅馆该怎样找出这样的房间？",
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
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "You'll meet all of this again. Part 35's database keeps a write-ahead log, and indexes with B-plus trees and this part's LSM trees. Part 39 puts copies on other machines. Part 45 prices durability in the cloud. Part 46 builds streaming systems on one long sequential log. And Part 50 works out availability from failure rates like those in chapter 12.":
        "这些你都会再遇到。第35部分的数据库保留一个预写日志，用 B+ 树和这一部分的 LSM 树建索引。第39部分把副本放到别的机器上。第45部分为云中的持久性标价。第46部分在一条长长的顺序日志上搭建流处理系统。第50部分则用第12章那样的故障率算出可用性。",
    # ------------------------------------------------------------------ the opening
    "Chapter 14 found that no LSM design wins on every cost. Could you at least spend the memory better?":
        "第14章发现，没有一种 LSM 设计能在每项代价上都取胜。至少能不能把内存花得更值？<bookmark mark='a'/>通常的树在每一层都给每个键同样多位的布隆过滤器。于是每层误判得一样频繁，查一个不存在的键，在每一层都浪费这么多。<bookmark mark='b'/>2017年，达扬、阿塔纳苏利斯和伊德雷奥斯注意到各层大小相差悬殊。给小层多加几位几乎不花什么。所以给小层每键多一些位，给大层少一些，直到每层的误判率与它的大小成正比。<bookmark mark='c'/>总内存不变，浪费的读少了三倍半。<bookmark mark='d'/>他们的下一个设计 Dostoevsky 在一棵树里混用分层与分级。怎样选择一种设计，并随着工作变化而改变它，仍是开放问题。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "Now our own machine. <bookmark mark='a'/> The disk appears as three registers that only the kernel can reach: a block number, a memory address, and a command. Store a one in the command, and the block is copied straight into memory. That's called direct memory access. <bookmark mark='b'/> The kernel gains a file system that reads PebbleFS, in two hundred and sixty instructions of Pebble assembly. It reads the superblock at boot, keeps four blocks in a cache, finds inodes, and follows their pointers, direct and indirect. <bookmark mark='c'/> There's a new system call, open, that walks a path from the root. And read now works on an open file, or on standard input when a shell has redirected it from a file. <bookmark mark='d'/> Run cat on slash novels slash emma, and two hundred thousand bytes come out exactly. It takes 201 block reads, in the order our Python file system says they should come.":
        "现在轮到我们自己的机器。<bookmark mark='a'/>磁盘表现为只有内核能碰的三个寄存器：块号、内存地址和命令。往命令里存一个一，这个块就被直接复制进内存。这叫直接内存访问。<bookmark mark='b'/>内核多了一个读 PebbleFS 的文件系统，两百六十条 Pebble 汇编指令。它在启动时读超级块，在缓存里留四个块，找 inode，再沿着它们的直接和间接指针走。<bookmark mark='c'/>新增了一个系统调用 open，从根开始走一条路径。read 现在可以读打开的文件，也可以读被 shell 从文件重定向过来的标准输入。<bookmark mark='d'/>对 /novels/emma 运行 cat，二十万字节一字不差地出来。它用了 201 次块读，顺序与我们的 Python 文件系统预测的完全一样。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "Now, how should a program replace a small file, such as your settings or a saved game? Our checker crashes each way of doing it, at every point, on ordered PebbleFS.":
        "那么，程序该怎样替换一个小文件，比如你的设置或存档？我们的检查器在有序模式的 PebbleFS 上，把每种做法的每一个点都崩溃一遍。<bookmark mark='a'/>原地覆写，在两次块写之间崩溃，就留下一半旧一半新。只记元数据的日志保护不了原地写的数据。<bookmark mark='b'/>经典做法是写一个新文件，再把它重命名盖过旧文件，因为 rename 是原子的。块立即分配时，它能挺过来。但有了延迟分配，重命名可能在新文件的数据都还没有块之前就落了盘。这时崩溃，留下一个空文件。2009年 ext4 推出时恰恰发生了这种事，用户丢了自己的设置。<bookmark mark='c'/>安全的做法：写新文件，fsync 它，重命名，再 fsync 目录。每次崩溃留下的要么是旧文件，要么是新文件。",
    # ------------------------------------------------------------------ the opening
    "Now a real failure. Eight disks of sixteen terabytes, in RAID 5, and one dies. To rebuild it, all seven survivors must be read from end to end. At perhaps a hundred megabytes a second, that's about 44 hours.":
        "现在来看一次真实故障。八块 16 TB 的盘组成 RAID 5，坏了一块。要重建它，得把七块幸存的盘从头读到尾。速度大约每秒一百兆字节，就是约 44 小时。<bookmark mark='a'/>这期间会出什么错？另一块盘可能坏掉。按规格书，概率是万分之三。按现场观察到的每年百分之三，约为千分之一。<bookmark mark='b'/>可重建要读九乘十的十四次方个比特。按规格，磁盘大约每十的十五次方个比特就有一个扇区读不出来，便宜的盘则是十的十四次方。按这样的比率，碰上不可读扇区的概率是百分之五十九，或者几乎必然。这些是最坏情况的上界，真实的盘通常好一些。但真正的危险是坏扇区，远甚于第二块盘。<bookmark mark='c'/>经典的平均数据丢失时间公式假设故障相互独立，给 RAID 5 算出几万年。<bookmark mark='d'/>所以才有 RAID 6、校验和，以及擦洗：定期读遍一切，趁着还有东西可以用来修复，把坏扇区找出来修好。",
    # ------------------------------------------------------------------ the opening
    "Disks do that trick with the exclusive or, bit by bit, instead of a sum. The extra block is called the parity block. It's Part 28's simplest error-correcting code.":
        "磁盘也玩这一招，不过用的不是求和，而是逐位异或。多出来的那一块叫校验块。它就是第28部分最简单的纠错码。<bookmark mark='a'/>坏了任意一块盘，我们知道是哪一块。它的每个块就是幸存者的异或，校验块也算在内。<bookmark mark='b'/>但改一个块很贵。先读旧数据和旧校验，再写新数据和新校验。一个块要四次磁盘操作。这就是小写问题，也是数据库常常偏爱镜像的原因。<bookmark mark='c'/>RAID 6 再加一个校验块，是在256个元素的域上的加权和，第28部分的 Reed-Solomon 码用的就是这个域。两个方程，两个未知数：任意两块坏盘都能重建。我们的实现把六块盘中丢两块的全部十五种情形都精确重建了出来。",
    # ------------------------------------------------------------------ the opening
    "A third answer to crashes: never overwrite anything. Build the new bridge beside the old. NetApp's WAFL file system did this in 1994, and ZFS and btrfs later. The whole file system is a tree of blocks hanging from one root.":
        "对付崩溃的第三种答案：什么都不覆写。在旧桥旁边造新桥。NetApp 的 WAFL 文件系统在1994年这么做，后来是 ZFS 和 btrfs。整个文件系统是一棵挂在一个根上的块树。<bookmark mark='a'/>要改一个数据块，就把新内容写进一个新块。它的父块现在得指向别处，于是父块也写一份新的，如此一直到一个新的根。<bookmark mark='b'/>在我们这棵三层的树里，这是四个块。其余的全部由新旧两棵树共享。<bookmark mark='c'/>最后一步是一次小小的写。固定位置上的超级根块切换到新的根。这就是换路牌。<bookmark mark='d'/>在这之前崩溃，旧树原封不动。之后崩溃，新树完整无缺。没有日志要重放，也没有什么要 fsck 做的。",
    # ------------------------------------------------------------------ the opening
    "So somebody has to clean up. The cleaner reads some segments, packs the live blocks together, writes them out, and the old segments are free again.":
        "所以得有人打扫。清理器读进一些段，把其中有效的块挤到一起写出去，旧段就又空了。<bookmark mark='a'/>这要花多少？假设一个段有百分之八十还有效。清理器读整段，写回百分之八十，只换来百分之二十的空间给新数据。一般地说，有效比例为 u 时，新数据每一字节要花二除以一减 u 字节的磁盘流量。磁盘越满，代价就越会爆炸。<bookmark mark='b'/>我们仿照罗森布鲁姆的模拟，结果比这条线好，因为清理器可以挑最空的段。<bookmark mark='c'/>现在把百分之九十的写集中到十分之一的文件上。贪心清理器只多得一点点好处。<bookmark mark='d'/>罗森布鲁姆的成本收益策略要好得多，下一张图会说明原因。",
    # ------------------------------------------------------------------ the opening
    "In 1992 Rosenblum and Ousterhout asked whether a whole file system could be a logbook.":
        "1992年，罗森布鲁姆和奥斯特豪特问：整个文件系统能不能就是一本航海日志？<bookmark mark='a'/>内存已经大到多数读都能由它满足，所以磁盘主要在写。而散落各处的小写，正是它做得最慢的事。<bookmark mark='b'/>那就把每个改动都攒起来，文件数据和 inode 一视同仁，一起写出去，成为长长的一段，用磁盘的全速。绝不原地写任何东西。<bookmark mark='c'/>可这样 inode 每变一次就换一个地方。所以一张记着每个 inode 在哪里的映射表也写进日志，而磁盘上一个固定的位置，也就是检查点，指出最新的映射表在哪里。崩溃之后，从那里开始往前读。<bookmark mark='d'/>麻烦在于：每次覆写都留下一个作废的旧副本，磁盘变得千疮百孔。",
    # ------------------------------------------------------------------ the opening
    "The first defence is order. Most of the damage comes from a pointer that reaches the disk before the thing it points to, like a guest in the book whose room was never marked.":
        "第一道防线是顺序。大部分损害来自一个指针先于它所指的东西到达磁盘，就像客人进了登记簿，房间却没有标上。<bookmark mark='a'/>所以分配时，先写数据，再写位图，再写间接块，再写 inode，最后写目录项，中间各刷新一次。<bookmark mark='b'/>释放时反过来：先清除指针。<bookmark mark='c'/>检查器证实了这一点。小心排序之后，没有一次崩溃会造成损坏，也没有文件读出错误字节。最多泄漏一个块或一个 inode，fsck 可以慢慢回收。<bookmark mark='d'/>代价是等待：十三次刷新而不是五次。甘格和帕特的软更新保持同样的顺序却不必等待，办法是记住缓冲中的哪些块依赖哪些块。FreeBSD 已经用了几十年。",
    # ------------------------------------------------------------------ the opening
    "How much does it matter where the blocks are? We take one file of four megabytes, lay it out in three ways on our model disk, and read it.":
        "块放在哪里，到底有多要紧？我们取一个四兆字节的文件，在模型磁盘上用三种方式摆放，再读一遍。<bookmark mark='a'/>单独写入时，它的块连成一排，读它要 41 毫秒。光是让这么多数据从磁头下经过，盘片就需要 28 毫秒。<bookmark mark='b'/>旁边另有一个文件同时增长时，两个文件轮流分块，所以每隔一个块就是邻居的。在模型里磁头等空隙转过去，代价不到两倍。<bookmark mark='c'/>在一块用旧的磁盘上，空闲块四散，每个块都要一次寻道。十七秒：慢了四百倍。即使没有机械臂的闪存也慢了两百倍，因为它要服务四千个小请求，而不是几个大请求。",
    # ------------------------------------------------------------------ the opening
    "The first Unix file system put a block wherever there was a gap. So after a while, a file's blocks lay all over the disk.":
        "最早的 Unix 文件系统，哪里有空就把块放在哪里。所以用上一阵子，一个文件的块就散落得满盘都是。<bookmark mark='a'/>在伯克利测得，它只发挥出磁盘能力的百分之二左右。<bookmark mark='b'/>1984年，麦库西克和同事们造出了快速文件系统。它把磁盘分成一个个街区，叫做柱面组，每组都有自己的位图、inode 和数据，挨在一起。<bookmark mark='c'/>文件和它所在的目录放在同一个街区，这样列目录和读文件都不用跑远。<bookmark mark='d'/>很大的文件每隔一段就换到一个新组，以免挤占邻居。<bookmark mark='e'/>块也增大到四千字节。这些合在一起，让文件系统快了许多倍。",
    # ------------------------------------------------------------------ the opening
    "The answer is that trick with the crossed-out number. It's a piece of software inside every drive, called the flash translation layer.":
        "答案就是划掉旧号码的那一招。它是每块闪存盘里的一段软件，叫做闪存转换层。<bookmark mark='a'/>计算机写 A、B、C、D 四页，它们按顺序进入下一个空闲页。<bookmark mark='b'/>现在它改写 B。盘不碰旧页。它把新的 B 写进下一个空闲页，把旧的标成作废，再更新那张“什么在哪里”的映射表。A 也一样。<bookmark mark='c'/>空闲页用完时，垃圾回收器挑一个块，把其中仍然有效的页复制到一个新块，再把它擦除。<bookmark mark='d'/>这些复制没有人要求过。计算机每写一页，闪存要写几页？这个比值叫做写放大，它既耗速度，又耗寿命。",
    # ------------------------------------------------------------------ the opening
    "A drive has three more jobs.":
        "一块闪存盘还有三件事要做。<bookmark mark='a'/>第一，把磨损分摊开。把百分之九十的写入集中到十分之一的数据上，写放大几乎不变。但最忙的块被擦除的次数接近平均的三倍，会最先报废。所以盘把很少变化的数据搬到磨损多的块上，让它们歇一歇。这叫磨损均衡。<bookmark mark='b'/>第二，盘不知道你删除了哪些文件，所以老老实实地一直复制它们。TRIM 就是告诉它的那条命令。修剪掉五分之一的空间，写放大从七点五降到大约二。<bookmark mark='c'/>第三，一块盘是几十个能同时工作的芯片。NVMe 给了它成千上万个队列，每个核心一个，于是核心与芯片之间不再隔着锁。",
    # ------------------------------------------------------------------ the opening
    "Ten light switches can be set in one thousand and twenty-four ways. You could try them all before lunch.":
        "十个电灯开关，有一千零二十四种组合。午饭前你就能全试一遍。<bookmark mark='a'/>二十个开关就有一百万种。每次试一秒，不睡觉也要十二天。<bookmark mark='b'/>五十个，需要的时间比人类在地球上存在的时间还长。<bookmark mark='c'/>所以把什么都试一遍，很快就行不通了。要确信一样东西可靠，你需要另一种论证。",
    # ------------------------------------------------------------------ the opening
    "To hear the ninth song on a cassette, you wind past the other eight.":
        "要听磁带上的第九首歌，你得先绕过前面八首。<bookmark mark='a'/>换成唱片，把唱针抬起来，想放哪儿就放哪儿。<bookmark mark='b'/>到现在为止，我们的小计算机只有磁带：那些小说从第一个字到最后一个字，只从眼前走一遍。<bookmark mark='c'/>今天，它得到了一样可以跳来跳去的东西。接下来，它得学会按名字找东西。",
    # ------------------------------------------------------------------ the opening
    "You could walk every receipt to the filing cabinet the moment you get it.":
        "每拿到一张收据，你都可以马上走到文件柜前把它归档。<bookmark mark='a'/>拉开抽屉，找到对的文件夹，放进去，再走回来。一天四十趟。<bookmark mark='b'/>或者先扔进托盘。托盘满了，排一次序，一趟全部归档。<bookmark mark='c'/>第二种办法少走很多路。可现在有人来要一张收据时，就有两个地方要找了。",
    # ------------------------------------------------------------------ the opening
    "\"Did you post my letter?\" \"Yes.\"":
        "“我的信你寄了吗？”“寄了。”<bookmark mark='a'/>它在门厅的桌上。或者在大衣口袋里。或者在街角的红色邮筒里，等着邮车。<bookmark mark='b'/>对某个人来说，每一种都算“寄了”。<bookmark mark='c'/>可要是大衣被送去干洗，只有其中一种能幸免。当程序说它已经保存了你的工作，它指的是哪一种？",
    # ------------------------------------------------------------------ the opening
    "A theatre fits forty new light bulbs on the same day, all out of the same box.":
        "一家剧院在同一天装上四十只新灯泡，全来自同一个箱子。<bookmark mark='a'/>包装上说能用好多年。很长一段时间里，也确实什么事都没有。<bookmark mark='b'/>然后有一只灭了。舞台工人换上新的，同一个星期里又灭了两只。<bookmark mark='c'/>当然会这样。同一箱，同样的年龄，同样的热。谁要是指望它们一次只坏一只，现在就站在黑暗里了。",
    # ------------------------------------------------------------------ the opening
    "Three friends each remember one number: four, seven and two.":
        "三个朋友各记住一个数：四、七和二。<bookmark mark='a'/>第四个朋友只记住总和，十三。<bookmark mark='b'/>有一个人病了，正是记着七的那位。<bookmark mark='c'/>这个数丢了吗？没有。十三减四，再减二。只多一个朋友，就保护了三个人，不管缺的是谁。这是一种非常便宜的保险。",
    # ------------------------------------------------------------------ the opening
    "A town needs to replace its only bridge.":
        "一座小镇要更换唯一的一座桥。<bookmark mark='a'/>可以封桥，拆掉，然后祈祷中途别出岔子。<bookmark mark='b'/>也可以在旧桥旁边造新桥，车照样走。<bookmark mark='c'/>然后在某个夜里，把路牌一换。在那一分钟之前，人人走的都是一座完整的桥。在那之后，人人走的也是一座完整的桥。没有中间状态。",
    # ------------------------------------------------------------------ the opening
    "A ship's logbook is never rubbed out.":
        "航海日志从来不擦改。<bookmark mark='a'/>船长不会翻回星期一那一页去更正船的位置。她把新位置写在下一行。<bookmark mark='b'/>这很快，因为笔总是停在该写的地方。<bookmark mark='c'/>可要知道船现在在哪儿，你得找到最新的那一条。而且簿子里大部分内容都过时了。磁盘能这样用吗？",
    # ------------------------------------------------------------------ the opening
    "You want to rearrange every spice jar in the kitchen, and you might be called away at any moment.":
        "你想把厨房里每个调料瓶重新摆一遍，可随时都可能被叫走。<bookmark mark='a'/>于是你先写下每样东西要放到哪里，在最下面签上名。然后才开始搬瓶子。<bookmark mark='b'/>如果签名之前你就不见了，把纸条扔掉就行。什么都还没动。<bookmark mark='c'/>如果签名之后你不见了，谁都可以拿起纸条，把活干完。这个签名做的事可真巧妙。",
    # ------------------------------------------------------------------ the opening
    "At a small hotel, the clerk writes a new guest in the book, and then marks the room as taken on a board. Two steps.":
        "在一家小旅馆，前台先把新客人写进登记簿，再到一块板上把房间标成已住。两步。<bookmark mark='a'/>今晚，电话正好在中间响了。<bookmark mark='b'/>客人已经拿着钥匙上楼。可板上写着十二号房空着，于是下一位客人也拿到了它的钥匙。<bookmark mark='c'/>没有人犯错。只是有人被打断了。第二天早上，旅馆该怎样找出这样的房间？",
    # ------------------------------------------------------------------ the opening
    "A good supermarket puts the pasta next to the sauce.":
        "好的超市会把意大利面放在酱料旁边。<bookmark mark='a'/>要是酱料挨着鞋油，奶酪在最远的角落，你照样能买齐晚饭。只是要多走很多路。<bookmark mark='b'/>这件事不是定一次就完了。新货来了，哪里有空就塞在哪里。<bookmark mark='c'/>两年以后，一顿晚饭散落在整个店里。磁盘也正是这样变老的。",
    # ------------------------------------------------------------------ the opening
    "Moving day. Three hundred brown boxes, all alike, and somewhere in there is the kettle.":
        "搬家这天。三百个棕色纸箱，长得一模一样，水壶就在其中某一个里。<bookmark mark='a'/>给纸箱编上号，再列一张什么在哪儿的清单。<bookmark mark='b'/>可清单也得一起搬，也要放进某个箱子。哪一个呢？<bookmark mark='c'/>这得所有人事先说好。比如，零号箱。我们马上要给一块磁盘装箱，就从这里开始。",
    # ------------------------------------------------------------------ the opening
    "You can save one person in your phone twice, as Mum and as Helen.":
        "你可以在手机里把同一个人存两次，一次叫妈妈，一次叫海伦。<bookmark mark='a'/>两个名字，一个号码。<bookmark mark='b'/>删掉“妈妈”，并没有谁消失。“海伦”照样能打通。<bookmark mark='c'/>把“海伦”也删掉，你的手机就再也找不到她了。名字从来就不是那个人。文件和它们的名字也是这样。",
    # ------------------------------------------------------------------ the opening
    "Suppose the only way to rub anything off a whiteboard were to wipe the whole board.":
        "假设擦白板的唯一办法，就是把整块板全擦掉。<bookmark mark='a'/>要改一个写错的电话号码，你得先把别的内容全抄到别处。<bookmark mark='b'/>你很快就会学到一招。把旧号码划掉，在空角落写上新的，继续用。<bookmark mark='c'/>直到再也没有空角落。你手机里的存储就是在这条规矩下工作的。",
    # ------------------------------------------------------------------ the opening
    "A courier has a hundred parcels to deliver.":
        "一位快递员有一百个包裹要送。<bookmark mark='a'/>如果都在同一条街上，走一个上午就行：停下，放下，下一家。<bookmark mark='b'/>如果分布在全城一百个地址，还是那一百个包裹，却要送好几天。<bookmark mark='c'/>这些时间几乎都没花在递包裹上，而是花在路上。旋转的磁盘也是这样算账的。",
    # ------------------------------------------------------------------ the opening
    "You leave for the shop with six things to buy, all in your head.":
        "你出门去买六样东西，全记在脑子里。<bookmark mark='a'/>在大门口，邻居拉着你聊了几句。等你再往前走，六样里已经忘了两样。<bookmark mark='b'/>所以下一次你写了张清单。写字比记在脑子里慢，还得先找到笔。<bookmark mark='c'/>可到了明天，纸上还记得。计算机也得做同样的取舍。",
    # ------------------------------------------------------------------ Hook
    "You add a line to a file, and the power fails.":
        "你往文件里加了一行，然后断电了。<bookmark mark='a'/>磁盘上现在是什么？要追加一个块，文件系统必须改动三个块：一个位图，把某个空闲块标成已用；"
        "那个块本身，装着新数据；还有文件的 inode，让它指向这个块，并记下新的长度。<bookmark mark='b'/>在内存里，三者同时改变。可磁盘一次只写一个块，"
        "而且为了速度，它可以随意调换顺序。<bookmark mark='c'/>所以一次崩溃可能在磁盘上留下这三者的任意子集。八种可能的磁盘。",
    "Here they are, all eight, each mounted and checked.":
        "这就是全部八种，每一种都挂载并检查过。<bookmark mark='a'/>什么都没写：旧文件，完好无损。只写了数据：也没问题，新块闲置着。<bookmark mark='b'/>"
        "有位图没有 inode：一个块被标成已用，却不属于任何人。这是泄漏，无害但浪费。<bookmark mark='c'/>有 inode 没有位图：文件指向一个位图认为空闲的块，"
        "下一个写入的文件也会被分到它。这是损坏。<bookmark mark='d'/>最糟的是：有位图和 inode，却没有数据。检查器完全看不出问题。可文件的结尾现在是那个块"
        "以前装的东西：这里，是某个已删除文件里的一个密码。<bookmark mark='e'/>在四种常见操作上，我们的检查器找到了 34 个让文件系统损坏的崩溃点，"
        "以及 22 个读出错误字节的崩溃点。有了日志，每一个都完好恢复。这一部分讲的就是为什么。",
    "This is Part 34 of Computer Science, Built: Storage":
        "这是计算机科学，从零搭建，第34部分：存储，操作系统这一幕的最后一部分。<bookmark mark='a'/>我们从最底层开始，从磁盘和闪存开始，为两者各建一个"
        "时间模型。我们搭一个 Unix 文件系统，把它的块放在读起来快的地方。然后在每一个点上让它崩溃，每次都检查，再逐一建起防线：小心排序、日志、"
        "日志结构、带校验和的写时复制树，以及 RAID，并用上磁盘真实的故障率。我们会问 fsync 承诺了什么、应用程序必须做什么，认识大多数现代数据库背后的"
        " LSM 树，最后让 PebbleOS 从它自己的文件系统里读出那三十部小说。",
    # ------------------------------------------------------------------ Persist
    "Chapter one. Persistence.": "第1章。持久性。",
    "Part 9 drew the memory hierarchy, and stopped at main memory.":
        "第9部分画出了存储层级，停在了主存。主存之下是外存。<bookmark mark='a'/>放在时间刻度上，寄存器三分之一纳秒就能响应，一级缓存大约一纳秒，"
        "主存大约一百纳秒。<bookmark mark='b'/>然后是一道鸿沟。闪存读一个随机页大约要八十微秒。<bookmark mark='c'/>旋转的磁盘大约要十三毫秒。"
        "如果读一次内存要一秒，读一次磁盘就要一天半。<bookmark mark='d'/>闪存填平了这道鸿沟的大部分，但外存仍比内存慢上千倍，这一部分的一切都由此而来。",
    "Why have storage at all?":
        "为什么非要有外存？<bookmark mark='a'/>因为内存会遗忘。主存的一个比特是电容上的一点电荷，它会慢慢漏掉；第5部分的 DRAM 每六十四毫秒刷新一次，"
        "断电之后，里面的内容几分钟内就会消散。<bookmark mark='b'/>外存不需要电也能留住比特：在旋转盘片上是一小块磁化区域，在闪存里是困在绝缘层后面的电荷。"
        "它能保存许多年。代价是外存只能整块地读写，而且慢。<bookmark mark='c'/>1956 年 IBM 的第一台磁盘，在五十张直径两英尺的盘片上存了五百万个字符。"
        "一块现代硬盘，同样的原理，在掌心大小的盒子里装下了它的四百万倍。",
    "Underneath all the variety, the operating system sees one simple thing":
        "形形色色的设备底下，操作系统看到的是一样简单的东西：一个编了号的块数组。<bookmark mark='a'/>它可以读第 n 块，或写第 n 块；没有更小的单位。"
        "设备用 512 字节或 4 KB 的块；我们的文件系统用 1 KB。<bookmark mark='b'/>这个接口的两个事实支撑着整个这一部分。写一个块是原子的：崩溃之后，"
        "这个块要么是旧内容，要么是新内容。<bookmark mark='c'/>但写两个块就不是了。崩溃可能落在两次写之间，磁盘甚至可能先完成了第二次。"
        "<bookmark mark='d'/>说到底，文件系统和数据库都是用小的原子变化搭出大的原子变化的方法。",
    # ------------------------------------------------------------------ Disks
    "Chapter two. Disks.": "第2章。磁盘。",
    "A hard disk is a stack of platters spinning on one spindle":
        "硬盘是一摞绕同一根主轴旋转的盘片，一条机械臂在每个盘面上方带着一个磁头。读一个块分三步。<bookmark mark='a'/>先是寻道：机械臂摆到正确的磁道。"
        "它先加速再刹车，所以所需时间按距离的平方根增长：到相邻磁道半毫秒，横跨整个盘面十六毫秒，平均将近九毫秒。<bookmark mark='b'/>然后是旋转："
        "磁头等着扇区转过来。每分钟 7200 转，转一圈 8.3 毫秒，平均等待是它的一半。<bookmark mark='c'/>然后是传输，扇区从磁头下经过时读出：每秒 150 兆字节，"
        "四千字节要 27 微秒。<bookmark mark='d'/>一次随机读：十三毫秒，几乎全花在等东西移动上。",
    "That waiting is the whole story of disk performance.":
        "这种等待就是磁盘性能的全部故事。<bookmark mark='a'/>按顺序读磁盘，寻一次道之后，每个块从磁头下经过时就到手：每秒 150 兆字节。"
        "<bookmark mark='b'/>在随机位置读四千字节的块，每一次都要一次寻道加半圈：每秒 77 次读，每秒三分之一兆字节。<bookmark mark='c'/>同一块磁盘，"
        "慢了将近五百倍。<bookmark mark='d'/>所以后面的一切都遵循这条规则：把会一起读的东西放在一起，写的时候写成长长的一段。文件系统、日志和数据库都是"
        "围绕它设计的。",
    "A busy disk has a queue of requests":
        "忙碌的磁盘有一队请求，服务的顺序很要紧。这是教科书上的例子：磁头在第 53 柱面，八个请求在排队。<bookmark mark='a'/>先来先服务在盘面上来回"
        "折返：移动 640 个柱面。<bookmark mark='b'/>最短寻道优先总是去最近的请求：236。<bookmark mark='c'/>SCAN，也就是电梯算法，朝一个方向扫过去，"
        "服务路上的所有请求，再掉头：这里是 299。<bookmark mark='d'/>C-SCAN 只朝一个方向扫，然后跳回起点，于是每个柱面的等待都差不多：322，不算回跳。",
    "Static queues hide the real problem":
        "静态的队列掩盖了真正的问题，所以这里模拟一块磁盘，每秒到达 72 个随机请求，接近它所能服务的上限。<bookmark mark='a'/>先来先服务勉强跟得上："
        "平均响应时间接近十分之一秒。<bookmark mark='b'/>最短寻道优先把平均值降到三分之一，但最坏情况很长：远在边缘的请求一次次输给更近的请求。这就是"
        "饥饿。<bookmark mark='c'/>SCAN 的平均值与之相当，等待却有上限，因为扫描总会回来。<bookmark mark='d'/>如今这些多半由磁盘自己来做：它接收一队命令"
        "并自行排序，因为只有它知道盘片转到了哪里。对于完全没有机械臂的闪存，Linux 常常干脆不做调度。",
    # ------------------------------------------------------------------ Flash
    "Chapter three. Flash.": "第3章。闪存。",
    "Flash stores a bit as charge trapped on a floating gate":
        "闪存把一个比特存成困在浮栅上、被绝缘层包住的电荷。它的这种构造决定了闪存盘所做的一切。<bookmark mark='a'/>芯片按页读取，一页几千字节，"
        "几十微秒。<bookmark mark='b'/>写入也按页，但只能写进已擦除的页：编程只能把比特往一个方向推。<bookmark mark='c'/>而擦除只能对整个块进行，一块有"
        "几百页，要几毫秒。<bookmark mark='d'/>更糟的是，每次擦除都会磨损一点绝缘层；如今高密度的芯片，每块只经得起几千次。<bookmark mark='e'/>所以你不能"
        "简单地覆写一页。原地改写四千字节，就意味着擦除并重写整个块，还把它磨损掉。",
    "The answer is a piece of software inside every drive":
        "答案是每块闪存盘里的一段软件，闪存转换层，而它是一个日志。<bookmark mark='a'/>主机写逻辑页 A、B、C、D，它们按顺序进入下一个空闲页。"
        "<bookmark mark='b'/>现在主机改写 B。盘不碰旧页：它把新的 B 写进下一个空闲页，把旧页标成作废，并更新从逻辑页到物理页的映射。A 也一样。"
        "<bookmark mark='c'/>空闲页用完了，于是垃圾回收器挑一个受害块，把其中仍然有效的页复制到一个新块，再擦除它。<bookmark mark='d'/>这些复制是主机"
        "从未要求过的写。闪存写的量与主机写的量之比，就是写放大，它既耗速度，又耗寿命。",
    "How bad is it?":
        "有多糟？我们模拟一块 256 个块的盘，把它写满，再往随机位置写入六倍容量的数据。<bookmark mark='a'/>真正要紧的参数只有一个：盘对主机隐藏起来的"
        "备用闪存，也就是预留空间。<bookmark mark='b'/>预留百分之七，这是消费级盘的典型值，主机每写一页，闪存要写七页半。预留百分之二十八，这是企业级的"
        "数字，大约两页半。<bookmark mark='c'/>这些点紧贴一个简单的估计：一加 p，除以二 p。预留少时，回收器的受害块大部分还活着，复制它就是主要的工作。"
        "<bookmark mark='d'/>改为回收最旧的块而不是最空的块，处处都稍差一些。",
    "Three more things every drive must handle.":
        "每块盘还得处理三件事。<bookmark mark='a'/>真实的流量是偏斜的。写入均匀分布时，各块磨损均匀。把百分之九十的写入集中到十分之一的数据上，"
        "写放大几乎不变，但最忙的块被擦除的次数接近平均的三倍，会最先报废。所以盘要做磨损均衡，把冷数据搬到磨损多的块上，让它们歇一歇。"
        "<bookmark mark='b'/>第二，盘不知道哪些页装的是你已删除的文件，还会老老实实地把它们往前复制。TRIM 就是文件系统告诉它的那条命令。"
        "修剪掉五分之一的空间，写放大从七点五降到大约二。<bookmark mark='c'/>第三，一块盘是几十个能同时工作的芯片。NVMe 给了它成千上万个队列，"
        "每个核心一个，于是核心与芯片之间不再隔着锁。",
    # ------------------------------------------------------------------ Files
    "Chapter four. Files and directories.": "第4章。文件与目录。",
    "To a program, a file is a name and an array of bytes.":
        "对程序来说，文件是一个名字和一个字节数组。操作系统把它拆成两半。<bookmark mark='a'/>那些字节不管在磁盘的哪里，都由一个 inode 描述："
        "一条小记录，写着文件的类型、大小、属主、权限和时间，以及它的块在哪里。inode 是编了号的。<bookmark mark='b'/>目录只是另一个文件，内容是一张"
        "把名字和 inode 号配对的表。<bookmark mark='c'/>所以路径是一步一步走的：根目录的表给出 novels 的 inode，novels 的表再给出 emma 的 inode。"
        "Multics 在 1965 年引入了这种目录树，Unix 让它变得简单。<bookmark mark='d'/>注意，名字并不是文件的一部分。它住在目录里，所以一个文件可以有好几个"
        "名字。",
    "Programs reach files through a handful of system calls":
        "程序通过一小组系统调用来访问文件，自早期 Unix 以来几乎没变。<bookmark mark='a'/>open 走一遍路径，只检查一次权限，返回一个小整数，即文件描述符。"
        "<bookmark mark='b'/>read 从当前偏移处复制字节，并把偏移往前推；lseek 可以把它移到任何地方。<bookmark mark='c'/>write 把字节复制进去，但通常"
        "只到内存，也就是页缓存。它在数据落盘之前很久就返回了。fsync 才是等到数据落盘的那个调用：第 13 章讲它真正意味着什么。<bookmark mark='d'/>在内核里，"
        "描述符是进程那张表的下标，表项指向一个记着偏移的打开文件条目，它再指向 inode。",
    "Because names live in directories, a file can have more than one.":
        "因为名字住在目录里，一个文件可以有不止一个名字。<bookmark mark='a'/>link 为同一个 inode 再加一个目录项，inode 记下它的链接数：二。"
        "<bookmark mark='b'/>unlink 删除一个名字。并没有删除文件的调用：最后一个名字没了、也没有进程还打开着它时，它的块才被释放。"
        "<bookmark mark='c'/>rename 原子地移动一个名字，即使目标文件已经存在；我们会倚重这一点。<bookmark mark='d'/>符号链接是另一回事：一个装着路径的"
        "小文件，打开时顺着它走。我们的文件系统有前三种，测试逐一检查。",
    # ------------------------------------------------------------------ SimpleFS
    "Chapter five. A simple file system.": "第5章。一个简单的文件系统。",
    "Now we build one: PebbleFS":
        "现在我们来搭一个：PebbleFS，一个仿照最初那种风格的小 Unix 文件系统，放在一块有八千个一千字节块的磁盘上。<bookmark mark='a'/>第零块是超级块，"
        "说明其他一切在哪里。<bookmark mark='b'/>然后是两个位图，每个 inode 一位、每个数据块一位，表示哪些空闲。<bookmark mark='c'/>然后是 inode 表："
        "256 个 64 字节的 inode，每块十六个。<bookmark mark='d'/>一个日志，第 8 章会用到。<bookmark mark='e'/>其余的，几乎整个磁盘，都用来放数据。"
        "这根条是按平方根比例画的；否则元数据会小得看不见。",
    "Here is a PebbleFS inode: sixteen words.":
        "这是一个 PebbleFS 的 inode：十六个字。<bookmark mark='a'/>类型、链接数、以字节计的大小。<bookmark mark='b'/>然后是十个直接指针，每个是一个"
        "数据块的编号：够一个十千字节的文件用。<bookmark mark='c'/>更大的文件，一个一级间接指针指向一个装着另外 256 个指针的块。<bookmark mark='d'/>"
        "一个二级间接指针指向一个由 256 个指针组成的块，每个指针又指向这样一个块：再多六万五千个。<bookmark mark='e'/>所以最大的文件略超过 64 兆字节。"
        "这棵树是故意不对称的：大多数文件很小，根本不需要间接块，而一个大文件每 256 个块才多付一次读。",
    "Watch the disk while a program opens slash novels slash emma":
        "看着磁盘，一个程序打开 /novels/emma 并读它。这是 PebbleOS 的内核在做，也就是第 15 章要搭的那个，每个块都记录下来。<bookmark mark='a'/>"
        "启动时，读超级块。<bookmark mark='b'/>然后从 inode 表读根目录的 inode。<bookmark mark='c'/>根目录的块：条目 novels 给出 inode 2。它的 inode "
        "在同一个表块里，已经在内核的缓冲区中，不用再读。<bookmark mark='d'/>然后是 novels 目录，那里 emma 是 inode 3。<bookmark mark='e'/>然后是文件"
        "自己的块，一个接一个。二十万字节花了 201 次读：数据、一个间接块，以及查找路径时的四次读。",
    # ------------------------------------------------------------------ Locality
    "Chapter six. Locality.": "第6章。局部性。",
    "The first Unix file system put blocks wherever a free one happened to be.":
        "最早的 Unix 文件系统碰到哪个空闲块就用哪个。空闲块按释放的顺序串在一张链表上，所以用上一阵子，一个文件的块就散落得满盘都是。"
        "<bookmark mark='a'/>在伯克利测得，它只发挥出磁盘能力的百分之二左右。<bookmark mark='b'/>McKusick 和同事们 1984 年的快速文件系统把磁盘分成"
        "柱面组，每组自成一个小文件系统，位图、inode 和数据都挨在一起。<bookmark mark='c'/>文件的 inode 放在它所在目录的组里，它的块放在 inode 附近，"
        "这样列目录和读文件都在一个地方。<bookmark mark='d'/>很大的文件每隔一段就换到一个新组，以免挤占邻居。<bookmark mark='e'/>块也增大到四千字节。"
        "这些合在一起，让文件系统快了许多倍。",
    "We can measure this with PebbleFS and the disk model.":
        "我们可以用 PebbleFS 和磁盘模型来测。一个四兆字节的文件，按三种方式布局，然后完整读一遍。<bookmark mark='a'/>单独写入时，它的块连成一排，"
        "读它要 41 毫秒，接近盘片让这么多数据从磁头下经过所需的 28 毫秒。<bookmark mark='b'/>旁边另有一个文件同时增长时，两个文件轮流分块：每隔一个块"
        "就是邻居的。在模型里磁头只需等空隙转过去，所以代价不到两倍；但现在每一段只有一个块长。<bookmark mark='c'/>在一块老化的磁盘上，空闲块四散，"
        "每个块都要一次寻道。十七秒：慢了四百倍。即使没有机械臂的闪存也慢了两百倍，因为它要服务四千个小请求，而不是几个大请求。",
    "Modern file systems push the idea further.":
        "现代文件系统把这个思路推得更远。<bookmark mark='a'/>它们不再每块一个指针，而是记录区段：一个起始块加一个长度。一个 ext4 区段能映射长达"
        " 128 兆字节的一段，所以一个连续的大文件用几条记录就能描述，而不是成千上万个指针。<bookmark mark='b'/>延迟分配要等数据最终写出时才决定块放在"
        "哪里，到那时文件系统已经知道文件有多大，两个一起增长的文件也不再交错。<bookmark mark='c'/>知道自己大小的程序还可以预先保留一段。"
        "<bookmark mark='d'/>在闪存上，盘本来就会在文件系统底下重新映射块，但大的顺序请求仍胜过小而分散的请求。不过延迟分配是有代价的，第 13 章会让我们"
        "付这笔账。",
    # ------------------------------------------------------------------ Crash
    "Chapter seven. Crash consistency.": "第7章。崩溃一致性。",
    "What does it mean for a file system to survive a crash?":
        "文件系统挺过一次崩溃，是什么意思？它的各个结构必须彼此一致。Unix 的工具 fsck，也就是文件系统检查，查的正是这些。<bookmark mark='a'/>每个在用的块"
        "都标为已用。<bookmark mark='b'/>每个标为已用的块都属于某个文件；否则它就泄漏了，浪费空间但不伤害任何东西。<bookmark mark='c'/>没有哪个块属于"
        "两个文件。<bookmark mark='d'/>每个目录项都指向一个活着的 inode。<bookmark mark='e'/>链接数与名字数相符。<bookmark mark='f'/>大小有块覆盖。"
        "我们的 fsck 检查全部六条，还能修复。<bookmark mark='g'/>任何检查器都看不见的，是一个完全一致、却装满了错误字节的文件，就像开场那样。",
    "To study this honestly we need every crash":
        "要诚实地研究这件事，我们需要每一种崩溃，而不是几次运气好的。所以文件系统把它做的每次块写和每次刷新都记录下来。<bookmark mark='a'/>刷新是一道"
        "屏障：它之前的写已经安全落盘。最后一次刷新之后的那些写，磁盘可能做了其中任意子集，顺序任意。<bookmark mark='b'/>对每一种可能的磁盘，检查器把它"
        "挂载上，运行 fsck，再把文件读回来。<bookmark mark='c'/>四种日常操作：追加、创建、删除链接、重命名。<bookmark mark='d'/>像开场那样毫不讲究地写，"
        "它们给出 126 个崩溃点。其中 34 个让文件系统损坏，另有 22 个读出错误的字节。",
    "The first defence is order.":
        "第一道防线是顺序。大部分损害来自一个指针先于它所指的东西到达磁盘。<bookmark mark='a'/>所以分配时，先写数据，再写位图，再写间接块，再写 inode，"
        "最后写目录项，中间各刷新一次。<bookmark mark='b'/>释放时反过来：先清除指针，再释放它指向的东西。<bookmark mark='c'/>检查器证实了这一点。小心"
        "排序之后，没有一个崩溃点是损坏的，也没有文件读出错误字节。崩溃最多泄漏一个块或一个 inode，fsck 可以慢慢回收。<bookmark mark='d'/>代价是等待："
        "十三次刷新而不是五次。Ganger 和 Patt 的软更新保持同样的顺序却不必等待，办法是记住缓冲中的哪些块依赖哪些块，FreeBSD 已经用了几十年。",
    "Fsck itself has two problems.":
        "fsck 本身有两个问题。<bookmark mark='a'/>不管出了什么错，它都得读遍每个 inode 和每个目录，所以代价随磁盘增长：磁盘大四倍，读的次数也差不多多四倍。"
        "<bookmark mark='b'/>在好几 TB 的磁盘上，这意味着每次停电之后机器都要停摆几个小时。<bookmark mark='c'/>而且它恢复的是一致性，不是正确性：它能让"
        "各结构彼此相符，却完全不知道任何文件该装什么。<bookmark mark='d'/>如果文件系统在动手之前，先把要做的事写下来呢？那恢复时只需读那张便条。",
    # ------------------------------------------------------------------ Journal
    "Chapter eight. Journaling.": "第8章。日志。",
    "A journal, or write-ahead log":
        "日志，或者说预写日志，是磁盘上一块保留区域，文件系统在那里写下它将要做的事。这是一次追加，每次块写按顺序排开。<bookmark mark='a'/>首先，在有序"
        "模式下，新数据直接写进它的块，然后刷新磁盘。还没有任何东西指向它，所以这是无害的。<bookmark mark='b'/>然后写进日志：一个描述块，说明这个事务改动"
        "哪些原位块，这里是位图和 inode，后面跟着它们新内容的副本。刷新。<bookmark mark='c'/>然后再写一个块：提交块。写一个块是原子的，所以这就是整个"
        "事务发生的那一刻。刷新。<bookmark mark='d'/>直到这时，位图和 inode 才被写到它们真正的位置，这叫检查点，然后清空日志，留给下一个事务。",
    "Now crash after each of those writes, and mount the disk.":
        "现在在每一次写之后让它崩溃，再挂载磁盘。<bookmark mark='a'/>在提交块之前，日志里是一个未完成的事务。恢复程序看不到提交，就把它扔掉：旧文件，"
        "完好无损。<bookmark mark='b'/>提交之后，恢复程序把日志里的块复制到原位，不管检查点有没有先到。重放两次结果相同，所以恢复途中崩溃也无害。新文件，"
        "完好无损。<bookmark mark='c'/>而且恢复只读日志：几个块，不管磁盘多大。这就是日志取代漫长 fsck 的原因。",
    "There is a choice about what goes through the journal.":
        "哪些东西走日志，是可以选择的。<bookmark mark='a'/>只记元数据，让数据块想什么时候落盘就什么时候落盘，结构总能保住。但有 90 个崩溃点让文件的结尾"
        "变成别人留下的旧字节。<bookmark mark='b'/>有序模式是 ext3 和 ext4 的默认模式，它在指向数据的元数据提交之前，先把数据写到原位，也就是我们刚才追踪的"
        "那样。每个崩溃点都完好恢复。<bookmark mark='c'/>连数据也记进日志同样安全，但每个数据块都要写两次。<bookmark mark='d'/>真实的日志还会批处理："
        "ext4 把许多操作的改动汇成一个事务，默认每五秒提交一次。",
    "Each flush makes the file system wait for the disk":
        "每次刷新都让文件系统等磁盘，所以去掉一次很有诱惑力。<bookmark mark='a'/>去掉日志副本与提交块之间的那次刷新，磁盘就可能先写提交块。"
        "<bookmark mark='b'/>检查器找到 25 个崩溃点：恢复程序看到了提交，重放日志，却复制进了从未为这个事务写过的块，也就是之前某个事务留下的过期内容。"
        "损坏，是恢复本身造成的。<bookmark mark='c'/>办法是把副本的校验和存进提交块。恢复程序只重放副本相符的事务，每个崩溃点都完好恢复。ext4 正是这样做的。"
        "<bookmark mark='d'/>这一切仍然建立在磁盘如实报告刷新的基础上，第 13 章会质疑这一点。",
    # ------------------------------------------------------------------ Lfs
    "Chapter nine. The log-structured file system.": "第9章。日志结构文件系统。",
    "In 1992 Rosenblum and Ousterhout asked a radical question.":
        "1992 年，Rosenblum 和 Ousterhout 提出了一个激进的问题。<bookmark mark='a'/>内存已经大到多数读都能由缓存满足，所以磁盘主要在做的是写。而散落在"
        "盘面各处的小写，正是它做得最慢的事。<bookmark mark='b'/>那就把每个改动都缓冲起来，文件数据和 inode 一视同仁，按顺序一起写出去，成为长长的一段，"
        "用磁盘的全速。绝不原地写任何东西。<bookmark mark='c'/>可这样 inode 每变一次就换一个地方。每个 inode 现在在哪里，也写进日志里的一张映射表，"
        "固定位置的检查点区域则指出最新的映射表在哪里。崩溃恢复从最后一个检查点开始往前读。<bookmark mark='d'/>麻烦在于：每次覆写都留下一个作废的旧副本，"
        "空闲空间变得千疮百孔。",
    "The cleaner reclaims the holes.":
        "清理器负责回收这些空洞。它读进一些段，把其中有效的块紧凑地写回去，旧段就又空了。<bookmark mark='a'/>要清理一个有效比例为 u 的段，它要读整段，"
        "写回其中的 u，换来 1 减 u 的空间给新数据。所以新数据每一字节要花二除以一减 u 字节的磁盘流量。如果清理器只能清理与磁盘平均一样满的段，磁盘一满，"
        "代价就会爆炸。<bookmark mark='b'/>我们仿照 Rosenblum 的模拟，结果比这条线好，因为清理器挑的是最空的段，它们比平均要空。<bookmark mark='c'/>"
        "数据分冷热时，百分之九十的写落在十分之一的文件上，贪心清理器只多得一点点好处。<bookmark mark='d'/>Rosenblum 的成本收益策略要好得多，下一张图"
        "会解释原因。",
    "Here is when each segment was cleaned, and how full it was.":
        "这是每个段被清理时有多满。<bookmark mark='a'/>贪心清理器总是挑最空的段。热段很快就空了，一遍又一遍地被清理。冷段装着很少变化的数据，空得很慢，"
        "很少成为最空的那个，便把零零碎碎的空闲空间长期攥在手里。<bookmark mark='b'/>Rosenblum 的成本收益规则，按释放出的空间可能保持空闲多久来加权："
        "一减 u，乘以数据的年龄，除以代价一加 u。<bookmark mark='c'/>这样一来，冷段在还相当满的时候就值得清理，因为一旦压紧，它就保持紧凑；热段则留到快空了"
        "再说。两个峰，正是论文报告的形状。<bookmark mark='d'/>这个思想比它的文件系统活得更久：每块闪存盘都运行着这样的清理器，每棵 LSM 树也是。",
    # ------------------------------------------------------------------ Cow
    "Chapter ten. Copy-on-write and checksums.": "第10章。写时复制与校验和。",
    "A third answer to crashes: never overwrite anything.":
        "对付崩溃的第三种答案：什么都不覆写。NetApp 的 WAFL 文件系统在 1994 年这么做，后来是 ZFS 和 btrfs。整个文件系统是一棵挂在一个根上的块树。"
        "<bookmark mark='a'/>要改一个数据块，就把新内容写进一个新块。它的父块现在得指向别处，于是父块也写一份新副本，如此一直到一个新的根。"
        "<bookmark mark='b'/>在我们这棵三层的树里，这是四个块，其余每个块都由新旧两棵树共享。<bookmark mark='c'/>最后一步是一次小小的写：固定位置上的"
        "超级根块切换到新的根。<bookmark mark='d'/>在这次写之前崩溃，旧树原封不动。之后崩溃，新树完整无缺。没有日志要重放，也没有什么要 fsck 做的。",
    "Copy-on-write makes a second idea cheap.":
        "写时复制让第二个想法变得廉价。<bookmark mark='a'/>反正子块一变父块就要重写，那就让父块在每个指针旁边存上子块的校验和。这就是第 29 部分的默克尔树。"
        "<bookmark mark='b'/>现在根的校验和为文件系统里的每个块作保。<bookmark mark='c'/>假设某个数据块里有一位腐坏了，或者磁盘返回了错误的块。传统的"
        "文件系统会把坏字节交给程序。这里，父块的校验和对不上，错误被逮住了。<bookmark mark='d'/>有了镜像，文件系统读另一份副本，检查它，再重写坏的那份。"
        "<bookmark mark='e'/>ZFS 对每个块都这样做，并在后台擦洗整个存储池，赶在有人读之前找出腐坏。",
    "And a third gift.":
        "还有第三份礼物。<bookmark mark='a'/>旧的根不释放而是留着，就得到一个快照：整个文件系统当时的样子，代价只是一个指针。<bookmark mark='b'/>在我们的树上"
        "写了十三次之后，当前版本加上周一的快照一共需要 113 个块，而两份完整拷贝需要 170 个：仍有五十七个是共享的。<bookmark mark='c'/>代价是有的。每次小"
        "写都要重写它上方的路径，而且因为没有东西原地更新，一个被零零碎碎改写的文件最后会四散分布。<bookmark mark='d'/>所以 ZFS 把几秒钟的写汇成一个"
        "事务组，共享的上层只为它们统一写一次。",
    # ------------------------------------------------------------------ Raid
    "Chapter eleven. RAID.": "第11章。RAID。",
    "In 1988 Patterson, Gibson and Katz argued":
        "1988 年，Patterson、Gibson 和 Katz 主张，一组小而便宜的磁盘，组织得当，就能胜过一块又大又贵的磁盘。<bookmark mark='a'/>条带化，即 RAID 0，"
        "把相邻的块分散到各盘上，让它们同时工作；但坏一块盘就丢掉一切。<bookmark mark='b'/>镜像，即 RAID 1，每个块存在两块盘上：容量减半，任一副本都行。"
        "<bookmark mark='c'/>RAID 5 给每个条带加一个校验块，并轮换由哪块盘存放，使没有一块盘成为瓶颈。它能挺过任意一块盘的丢失，代价是一块盘的容量。"
        "<bookmark mark='d'/>这张表概括了 N 块盘时的取舍。随机写是校验的弱点，原因马上就会看到。",
    "The parity block is the exclusive or of the data blocks in its stripe":
        "校验块是它所在条带中各数据块逐位的异或，也就是第 28 部分最简单的纠错码。<bookmark mark='a'/>坏了任意一块盘，我们知道是哪一块，所以它的每个块"
        "就是幸存者的异或，校验块也算在内。<bookmark mark='b'/>但更新一个块很贵。新的校验依赖旧的：先读旧数据和旧校验，再写新数据和新校验。一个块要四次"
        "磁盘操作。这就是小写问题，也是数据库常常偏爱镜像的原因。<bookmark mark='c'/>RAID 6 再加一个校验块 Q，是在 256 个元素的域上的加权和，也就是第 28"
        " 部分 Reed-Solomon 码所用的域。两个方程，两个未知数：任意两块坏盘都能重建。我们的实现把六块盘中丢两块的全部十五种情形都精确重建了出来。",
    "Now the arithmetic of a real failure.":
        "现在来算一次真实故障。八块 16 TB 的盘组成 RAID 5；坏了一块。重建它的内容意味着把七块幸存的盘从头读到尾，速度大约每秒一百兆字节：约 44 小时。"
        "<bookmark mark='a'/>这期间会出什么错？另一块盘可能坏掉。按规格书上的故障率，概率是万分之三；按现场观察到的每年百分之三，约为千分之一。"
        "<bookmark mark='b'/>可重建要读九乘十的十四次方个比特，而按规格，磁盘大约每十的十五次方个比特就有一个扇区读不出来，便宜的盘则是每十的十四次方个。"
        "按这样的比率，碰上不可读扇区的概率是百分之五十九，或者几乎必然。这些是最坏情况的上界，真实的盘通常好一些，但教训依然成立：危险不是第二块盘，"
        "而是坏扇区。<bookmark mark='c'/>经典的平均数据丢失时间公式假设故障相互独立，给 RAID 5 算出几万年，我们的模拟也与公式的模型吻合。"
        "<bookmark mark='d'/>所以有了 RAID 6、校验和，以及擦洗：定期读遍一切，趁冗余还在，把坏扇区找出来修好。",
    # ------------------------------------------------------------------ Field
    "Chapter twelve. Disks in the field.": "第12章。真实世界中的磁盘。",
    "Every reliability calculation so far took the numbers on the datasheet.":
        "到目前为止，每一个可靠性计算都用的是规格书上的数字。一百万小时的平均故障间隔，听起来像一百年。<bookmark mark='a'/>它的意思是，一大批盘每年坏掉"
        "的应当不到百分之一。<bookmark mark='b'/>2007 年，Schroeder 和 Gibson 查看了真实数据中心里大约十万块盘的更换记录。典型的年更换率是百分之二到四，"
        "<bookmark mark='c'/>有些系统高达百分之十三。<bookmark mark='d'/>故障并不遵循教科书上的浴盆曲线，先平稳多年再磨损：从第二年起，故障率就稳步上升。"
        "<bookmark mark='e'/>而且故障成簇出现。换掉一块盘，很快再换一块的可能性就变大，这恰恰是 RAID 的算术假定绝不会发生的。<bookmark mark='f'/>即使"
        "故障相互独立，换成真实的故障率，平均数据丢失时间也要缩短十倍以上。",
    "Whole-disk failures at least announce themselves.":
        "整盘故障至少会宣告自己。更糟的是那些不声不响的错误。<bookmark mark='a'/>潜在扇区错误是一个悄悄变得读不出来的扇区。一项针对一百五十万块盘的研究发现，"
        "32 个月内有百分之三点五的盘出现了这种错误，而且只有在有人去读时才会发现，那可能正是重建的时候。<bookmark mark='b'/>静默损坏是磁盘返回了错误的字节，"
        "却没有任何报错：同一个团队在那批盘中数出了四十多万次校验和不符。<bookmark mark='c'/>有些写被确认之后却丢失了，或者写到了错误的位置，磁盘自己的"
        "纠错码察觉不到，因为对它所附着的那个块来说，它是正确的。<bookmark mark='d'/>而中间的每一层，从固件到线缆再到内存，都可能造成破坏。",
    "What can be trusted, then?":
        "那还有什么可以信任？<bookmark mark='a'/>Saltzer、Reed 和 Clark 的端到端论证说，在路径中间做的检查不能为整条路径作保；只有两端的检查才能。磁盘自己"
        "的纠错保护的是盘片，却保护不了线缆、控制器，或写到了错误位置的数据。<bookmark mark='b'/>所以文件系统自己应当为写出的东西算校验和、在读入时验证，"
        "就像 ZFS 和 btrfs 那样，也像数据库对它们的页所做的那样。<bookmark mark='c'/>擦洗定期读遍一切，趁着用来修复的冗余还在，把潜在错误找出来修好。"
        "<bookmark mark='d'/>而因为整台机器、整栋楼也会出故障，最后一道防线是别处的副本，这是第 39 和第 45 部分的话题。",
    # ------------------------------------------------------------------ Fsync
    "Chapter thirteen. Fsync, and what applications must do.": "第13章。fsync，以及应用程序必须做什么。",
    "When a program writes, where do the bytes go?":
        "程序写数据时，字节去了哪里？<bookmark mark='a'/>用带缓冲的输入输出时，先进程序自己的缓冲区，连内核都看不到。<bookmark mark='b'/>然后进内核的"
        "页缓存。write 调用在这里就返回了，内核方便时再把页写回磁盘，大约三十秒以内。<bookmark mark='c'/>即便那时，磁盘也可能把它放在自己的易失缓存里。"
        "<bookmark mark='d'/>到这一步才算持久。<bookmark mark='e'/>fsync 是把一个文件推过每一层的调用：它的页、它的元数据，以及发给磁盘的一条刷新命令。"
        "<bookmark mark='f'/>新文件的名字住在它的目录里，所以目录也需要一次 fsync。<bookmark mark='g'/>而这一切，包括日志在内，都依赖于磁盘老老实实地执行"
        "刷新，有些便宜的盘并没有做到。",
    "Now the application's side.":
        "现在看应用程序这一边。一个程序要替换一个小文件，比如配置或存档，我们的检查器在有序模式的 PebbleFS 上，把每种做法的每一个点都崩溃一遍。"
        "<bookmark mark='a'/>原地覆写会撕裂它：在两次块写之间崩溃，留下一半旧一半新。只记元数据的日志保护不了原地写的数据。<bookmark mark='b'/>写一个新文件，"
        "再把它重命名盖过旧文件，是经典做法，因为 rename 是原子的。块立即分配时，它能挺过来。但有了延迟分配，重命名可能在新文件的数据都还没有块之前就落了盘。"
        "这时崩溃，留下一个空文件。2009 年 ext4 推出时恰恰发生了这种事，用户丢了自己的设置。<bookmark mark='c'/>安全的做法：写新文件，fsync 它，再重命名，"
        "再 fsync 目录。每个崩溃点留下的要么是旧文件，要么是新文件。",
    "Real programs get this wrong all the time.":
        "真实的程序总是在这里出错。<bookmark mark='a'/>2014 年，Pillai 和同事们做了一个工具，记录程序的系统调用，并探索文件系统所允许的崩溃状态。在十一个"
        "广泛使用的应用里，包括数据库和版本控制，它找到六十处崩溃会丢失或损坏数据的地方。<bookmark mark='b'/>部分原因在于，每个文件系统按自己的顺序持久化"
        "操作，而标准承诺得很少，所以在一个文件系统上安全的代码，换一个就可能失败。<bookmark mark='c'/>而在 2018 年，PostgreSQL 的开发者发现，当 Linux 没能"
        "把一页写回时，它只报告一次错误，随后就把这一页标成干净的。PostgreSQL 重试 fsync，重试成功了，那次写却悄无声息地丢了。<bookmark mark='d'/>教训是："
        "fsync 失败就意味着数据没了。不要重试。PostgreSQL 现在会停下来，从它自己的预写日志恢复，这正是第 35 部分接着讲的地方。",
    # ------------------------------------------------------------------ Lsm
    "Chapter fourteen. LSM trees.": "第14章。LSM 树。",
    "A B-tree updates its pages in place":
        "B 树原地更新它的页：每次插入都读一页再写回，是一次随机写。1996 年，O'Neil 和同事们提出了日志结构合并树，它从不这样做。<bookmark mark='a'/>一次 put"
        " 追加到一个日志里，供崩溃恢复，并插入内存中一张有序表，即内存表。完全没有寻道。<bookmark mark='b'/>内存表满了，就一次顺序地写出去，成为一个有序、"
        "不可变的段，即 SSTable。<bookmark mark='c'/>查找先查内存表，再从新到旧查每个段。每个段带一个布隆过滤器，第 20 部分的那种，所以不可能含有该键的段"
        "不用读就能跳过。<bookmark mark='d'/>段越积越多，所以在后台合并。谷歌的 Bigtable、LevelDB、RocksDB 和 Cassandra 都是这样构造的。",
    "There are two classic ways to merge.":
        "合并有两种经典方式。这是一棵很小的树，每个内存表四个条目，一次刷写一次刷写地长大。<bookmark mark='a'/>左边是分层合并，LevelDB 和 RocksDB 的默认"
        "方式。每层只有一个段，是上一层的三倍大。一个段到达某层时，直接并进该层的段，那个段被重写。<bookmark mark='b'/>右边是分级合并，Cassandra 的默认方式。"
        "一层最多攒三个段，攒满三个才把它们合成一个段，放到下一层。<bookmark mark='c'/>看看差别。分层合并段少，查找要看的地方少，但同样的数据被一遍又一遍地"
        "重写。分级合并每个条目每层只写一次，却留下许多段要查。",
    "Now at scale: two hundred thousand puts":
        "现在放大规模：二十万次 put，落在十万个键上，内存表一千条，大小比为十。<bookmark mark='a'/>三种代价。写放大：每写入一字节，磁盘写多少字节。"
        "读放大：每次查找读多少个段。空间放大：每个有效键存了多少条目。<bookmark mark='b'/>分层合并每个条目写大约十二次；分级合并大约两次。但分级合并留下"
        "十九个段，没有过滤器时，查一个不存在的键要把它们全读一遍。<bookmark mark='c'/>每键十位的布隆过滤器让两者的这项代价都几乎降到零。<bookmark mark='d'/>"
        "作为对比，B 树为了改一条一百字节的记录要写整整一个四千字节的页：四十倍的写放大，只有当树的很大一部分放得进内存时才会下降。<bookmark mark='e'/>"
        "没有哪种设计能在三项代价上同时取胜。Athanassoulis 和同事们把这称为 RUM 猜想，调优一棵 LSM 树，就是在这个三角形里选一个点。",
    # ------------------------------------------------------------------ PebbleDisk
    "Chapter fifteen. PebbleOS gets a disk.": "第15章。PebbleOS 有了磁盘。",
    "Now our own machine. PebbleOS gets a disk.":
        "现在轮到我们自己的机器。PebbleOS 有了一块磁盘。<bookmark mark='a'/>设备是 I/O 页上只有内核能碰的三个寄存器：块号、内存地址和命令。往命令寄存器里存"
        "一个一，这个块就被直接复制进内存：直接内存访问。<bookmark mark='b'/>内核多了一个读 PebbleFS 的文件系统，两百六十条 Pebble 汇编指令：启动时读超级块、"
        "一个四块的缓冲区缓存、找 inode，以及 bmap，它沿着直接、一级间接和二级间接指针找到块。<bookmark mark='c'/>新增了一个系统调用 open，从根开始走一条路径；"
        "read 现在可以读打开的文件，也可以读被 shell 从文件重定向过来的标准输入。<bookmark mark='d'/>对 /novels/emma 运行 cat，二十万字节一字不差地出来，用了"
        " 201 次块读，顺序与 Python 文件系统预测的完全一样。",
    "Now the Job's own data.":
        "现在是任务自己的数据。<bookmark mark='a'/>三十部小说写进一块 PebbleFS 磁盘，每部一个文件，两千五百万字节，fsck 查不出任何问题。<bookmark mark='b'/>"
        "全部读一遍要 24,640 次块读。按我们的分配器的布局，模型磁盘的机械臂只移动了 76 次，用于路径查找和间接块，整个语料半秒钟就流了出来。"
        "<bookmark mark='c'/>在一块老化的磁盘上，每个块都在别处，就要一百秒。在闪存上是十七毫秒，分散时是两秒。",
    "And one layer more.":
        "再往上一层。<bookmark mark='a'/>我们把《傲慢与偏见》的词频统计进第 14 章的 LSM 树。<bookmark mark='b'/>它的每个段都成了 PebbleFS 上的一个文件："
        "有序的八字节条目，写一次、永不修改，这正是文件系统最擅长处理的那种文件。<bookmark mark='c'/>查词时从新到旧把这些文件读回来，每个计数都正确。"
        "<bookmark mark='d'/>存储引擎就是这样：一个由文件搭成的结构，就像文件由块搭成一样。第 35 部分就在这个思想上搭一个数据库。",
    "So the ledger gets row twelve.":
        "于是账本有了第十二行。<bookmark mark='a'/>分词器现在从文件系统而不是磁带读取小说，再像第 31 部分那样，把词经管道送给任务程序。我们在 PebbleOS 读出的"
        "三十二段文字上拟合指令数，在留出的段落上检验拟合，再推算整个语料：26.5 亿条指令，计价方法与第十一行完全相同。<bookmark mark='b'/>通过真正的文件系统"
        "读取，内核的花费并不比读磁带多，每字节约二十二条指令，因为工作同样是逐字节的复制。<bookmark mark='c'/>新增的是磁盘：模型磁盘送出两千五百万字节要半秒钟。"
        "总共 2.66 秒。在闪存上，磁盘时间几乎消失；在老化的磁盘上要一百秒，将近计算时间的五十倍。块放在哪里，比读它们的代码更要紧。",
    # ------------------------------------------------------------------ Frontier
    "Chapter sixteen. Frontier: storage that can be trusted.": "第16章。前沿：可以信赖的存储。",
    "Chapter 14 found that no LSM design wins on every cost.":
        "第 14 章发现，没有一种 LSM 设计能在每项代价上都取胜。如今的研究把整个设计空间看作一个可以在其中航行的连续体。<bookmark mark='a'/>一个小例子。"
        "通常的树给每个段每键同样多位的布隆过滤器，于是每层的误判率都一样，查一个不存在的键在每一层都浪费这么多。<bookmark mark='b'/>Dayan、Athanassoulis "
        "和 Idreos 在 2017 年注意到，各层的大小相差悬殊。花在小层上的比特很便宜，所以给小层多一些、给最大的一层少一些，直到每层的误判率与它的大小成正比。"
        "<bookmark mark='c'/>总内存不变，浪费的读少了三倍半。<bookmark mark='d'/>他们的下一个设计 Dostoevsky 在一棵树里混用分层与分级；随着负载漂移，"
        "如何选择并改变这样的设计，仍是开放问题。",
    "Our checker tried every crash, and that does not scale.":
        "我们的检查器尝试了每一种崩溃，这样做无法扩展。<bookmark mark='a'/>两次刷新之间有 k 次写，磁盘就可能处于二的 k 次方种状态：三次写八种，十次写一千多种。"
        "穷举检查适用于小操作，不适用于整个程序。<bookmark mark='b'/>所以研究者转而证明。2015 年的 FSCQ 是一个在 Coq 证明助手中被证明正确的文件系统，用的是"
        "一种关于崩溃的逻辑：无论在哪一点崩溃，恢复都会到达其规约所允许的状态。<bookmark mark='c'/>Yggdrasil 把这类证明交给 SMT 求解器，做到了一键完成。"
        "<bookmark mark='d'/>CrashMonkey 走了另一条路，在短的操作序列上系统地测试 Linux 文件系统，在广泛使用的文件系统中发现了新的缺陷。<bookmark mark='e'/>"
        "还缺的是一个和 ext4 一样快、支持并发和延迟分配的已验证文件系统，以及一个准确描述真实磁盘究竟承诺了什么的模型。",
    "Chapter 3's translation layer hides flash":
        "第 3 章的转换层把闪存藏在可改写块这一旧接口后面，代价是写放大和备用容量。分区存储不再假装。<bookmark mark='a'/>叠瓦式磁盘的磁道像屋瓦一样相互"
        "叠压，2020 年为 NVMe 标准化的分区固态盘也一样，它们都把自己分成若干区。每个区只能在写指针处严格按顺序写，并整体重置。<bookmark mark='b'/>设备不再"
        "做清理，由主机来做，而主机可以从设计上就按顺序写。在我们的模拟器里，按顺序改写页的写放大恰好是一，同样的备用空间下随机写则是七点五。"
        "<bookmark mark='c'/>日志结构的软件天然适合分区：LFS、LSM 树、闪存文件系统。<bookmark mark='d'/>让其余的一切也跟上来，仍是开放问题。",
    "Six problems at the frontier.":
        "前沿上的六个问题。<bookmark mark='a'/>一个准确、可移植的模型，描述文件系统在崩溃后承诺了什么，让程序处处都能依赖。<bookmark mark='b'/>与最好的未经验证的"
        "文件系统一样快的已验证文件系统。<bookmark mark='c'/>随着负载变化，自动选择并重新选择 LSM 树的设计。<bookmark mark='d'/>按数据将活多久来安排它在闪存"
        "上的位置，而这事先没人知道，好让整块一起死去。<bookmark mark='e'/>能全速运行在分区设备上的文件系统和数据库。<bookmark mark='f'/>以及与现场相符的"
        "持久性模型，在那里故障跨磁盘、机架和站点相关联。这一部分最后的研究题提出了一个小而尖锐的问题：让一个操作安全所需的最少刷新。",
    # ------------------------------------------------------------------ Outro
    "What we built in this part.":
        "这一部分我们搭了什么。一个磁盘模型，在那里按顺序读比随机读快将近五百倍；一块模拟的闪存盘，带着它的转换层和垃圾回收器。一个 Unix 文件系统，在每次写时"
        "崩溃、每次都检查。各道防线：小心排序、带提交块的日志、日志结构及其清理器、带校验和的写时复制树、RAID 以及磁盘真实的故障率。fsync 意味着什么，LSM 树，"
        "以及 PebbleOS 从它自己的磁盘上读出小说。",
    "Where this comes back.":
        "这些内容会在哪里再出现。第 35 部分的数据库保留一个预写日志，用 ARIES 恢复，用 B+ 树和这一部分的 LSM 树建索引。第 39 部分把副本放到别的机器上，"
        "因为一台机器的盘永远不够。第 45 部分为云中的持久性标价。第 46 部分在分区日志上搭建流处理系统，那是数据中心规模的顺序写。第 50 部分则用第 12 章的"
        "故障率做可用性的算术。",
    "In practice. Use ext4 or XFS":
        "实践中。用 ext4 或 XFS，除非你需要校验和与快照，那就用 ZFS 或 btrfs。要持久地替换一个文件，写一个新文件，fsync 它，重命名盖过旧文件，再 fsync 目录；"
        "fsync 一旦失败，就当数据已经丢了。给闪存留些空余，开着 TRIM，留意它的磨损。用 RAID 6 或镜像保护大容量磁盘，定期擦洗，并记住 RAID 不是备份：它会忠实"
        "地复制你的错误。写多的数据选 LSM 引擎，读多的选 B 树，并按负载调整合并。",
    "Six problems, with full solutions in the part's notes.":
        "六道题，完整解答在这一部分的笔记里。可以在任何一道上暂停。第五道是动手题：教 PebbleOS 写文件，并用我们的检查器对你的代码做崩溃测试。最后一道标着星号，"
        "是研究题：让每个操作安全所需的最少刷新，小心排序只是它的近似。",
    "Next time, Part 35: Databases.":
        "下一次，第35部分：数据库。1970 年，Codd 说程序应当说明想要什么数据，而绝不说明怎么去找。由此产生了关系代数、一个搜索最便宜计划的优化器，以及让成千上万"
        "的用户仿佛各自独处的事务，即使经历崩溃也一样，用的正是这一部分的日志。任务变成一行 SQL。第35部分，数据库。",
    "The books and papers this part follows are on screen and in the notes.":
        "这一部分所依据的书和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
