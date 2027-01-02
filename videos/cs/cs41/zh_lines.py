"""Chinese narration for cs41: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第41部分：版本控制、构建与依赖"

CHAPTERS = {
    "Hook": "2005年的十天，以及我们自己的 git",
    "Objects": "1. git 的对象",
    "Merge": "2. 合并与二分查找",
    "Storage": "3. 存储历史",
    "Builds": "4. 构建系统",
    "Deps": "5. 依赖",
    "Ci": "6. 持续集成",
    "Delivery": "7. 持续交付",
    "Frontier": "8. 前沿：正确地合并与构建",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    "Next time, Part 42: the browser and the web.":
        "下一次，第42部分：浏览器与万维网。<bookmark mark='a'/>一个网址怎样变成像素：解析、文档树、布局和绘制；<bookmark mark='b'/>JavaScript 的事件循环，以及一帧画面的时间预算；<bookmark mark='c'/>同源策略，以及它挡住的攻击；<bookmark mark='d'/>还有让网页应用离线也能用的缓存和 Service Worker。",
    "Two people are fixing the plan for the same party.":
        "两个人在改同一场聚会的计划。<bookmark mark='a'/>一个把时间从星期六改到了星期天。<bookmark mark='b'/>另一个没看到这个改动，在下面加了一行：星期六去取蛋糕。<bookmark mark='c'/>两处改动在不同的行，互不冲突，于是都收了进去。蛋糕早到了一天。机器有可能发现吗？",
    "You come to a lake in early June, and you don't know how cold it is.":
        "六月初，你来到一个湖边，不知道水有多凉。<bookmark mark='a'/>你可以直接跳下去，让整个人同时知道。<bookmark mark='b'/>也可以先伸一个脚趾，再是脚，再到膝盖，每一步都还能回头。<bookmark mark='c'/>修改一个有几百万人在用的程序，就是这样一个湖。那么，脚趾该有多大？",
    "You have sixty-four blood samples to check for a rare illness.":
        "你有六十四份血样，要查一种罕见的病。<bookmark mark='a'/>有个窍门。从每份里各取一滴混在一起，只化验一次。如果是干净的，六十四个人就全都没事。<bookmark mark='b'/>如果不是，就分成两半，再化验。<bookmark mark='c'/>病很罕见时，这几乎省掉了全部工作。忙碌的程序员团队也用同样的办法检查他们的改动。",
    "You're planning a dinner. Ana will come only if there's fish. Ben can't be in the same room as fish.":
        "你在张罗一顿晚饭。Ana 说有鱼才来。Ben 没法和鱼待在同一间屋里。<bookmark mark='a'/>Cleo 要 Ben 来才来，Dan 要 Ana 或 Cleo 在才来。<bookmark mark='b'/>只有四个朋友时，在信封背面就能算出来。<bookmark mark='c'/>要是有四千个，计算机算得出来吗？你的程序里就坐满了这样的客人。",
    "The birthday cake is ready, and the candles are the wrong colour.":
        "生日蛋糕做好了，可蜡烛的颜色不对。<bookmark mark='a'/>你不会把蛋糕重烤一遍，换掉蜡烛就行。<bookmark mark='b'/>可要是面粉坏了，那蛋糕胚、夹心和糖霜就全得重来。<bookmark mark='c'/>该退回到哪一步，你一下就知道。当蛋糕是一个有几千个文件的程序时，计算机怎么知道？",
    "Your grandmother's soup recipe has changed forty times, and you'd like to keep every version.":
        "奶奶的汤谱改过四十次，你想把每一版都留下来。<bookmark mark='a'/>你可以每次都整份抄一遍。那会写满一个本子。<bookmark mark='b'/>也可以写：同上次，但放两个洋葱。<bookmark mark='c'/>可这样一来，想看第四十版，难道要从第一版开始，把每条备注都走一遍？git 要为几百万个文件找到这个平衡。",
    "You and a friend each take a copy of the same story home and fix it. Now there are two versions.":
        "你和朋友各带了同一篇故事的一份回家修改。现在有两个版本。<bookmark mark='a'/>你那份里，主角养的是狗。朋友那份里是猫。是谁改的？你说不出来。<bookmark mark='b'/>后来你在抽屉里找到了原稿，上面写的是狗。<bookmark mark='c'/>所以是朋友改的，你没改。那就留下猫。每一次合并都需要这个抽屉。",
    "In a folder there are three files: essay final, essay final two, and essay really final.":
        "文件夹里有三个文件：作文定稿、作文定稿二、作文真的定稿。<bookmark mark='a'/>你交的是哪一个？名字说明不了，因为名字是你自己编的。<bookmark mark='b'/>那就让每个名字由文件里面的内容算出来。改一个逗号，名字就变。<bookmark mark='c'/>名字相同的两个文件，就是同一个文件。git 就建立在这一个想法上。",
    "Git merges line by line, and lines know nothing about meaning.":
        "git 是逐行合并的，而行不懂得意思。<bookmark mark='a'/>两个人各加了一条导入，一条在列表中间，一条在末尾。逐行合并可能说这是冲突，尽管那只是一份要加载的清单。<bookmark mark='b'/>反过来更糟。一个人给函数改了名，另一个人加了一处用旧名字的调用。合并时悄无声息，程序却跑不起来了。<bookmark mark='c'/>结构化合并把每个版本当作代码来读，合并的是结构。Sven Apel 和同事们在2011年提出了它，Mergiraf 等较新的工具能处理许多语言。<bookmark mark='d'/>更深的问题还没有解决：一次能保证做到两个人本意的合并。",
    "Continuous integration means that everyone's work joins the main line at least once a day, and every change is tested. With hundreds of engineers, testing one change at a time is too slow. And two changes that each pass alone can still break things together.":
        "持续集成的意思是，每个人的工作每天至少并入主线一次，而且每个改动都经过测试。有几百名工程师时，一次测一个改动太慢。而两个单独都通过的改动，放在一起仍可能出问题。<bookmark mark='a'/>合并队列把改动排好顺序，一次测一批，放在排在前面的所有改动之上。这批通过，就全部进去。不通过，队列就不断对半分，找出坏的，放其余的进去。<bookmark mark='b'/>我们模拟了两万个改动。一百个里有一个坏的时，六十四个一批，平均每个改动只要八分之一次测试。十个里有一个坏的时，大批几乎总会失败，最好的批量大约是四。<bookmark mark='c'/>不管怎样，进去的只有测过的组合，所以主线一直能用。Uber、GitHub 和 GitLab 就是这样每天放行几千个改动的。Uber 的系统甚至会预测每个改动有多大可能失败。有风险的单独测，稳妥的成大组测。",
    "But that's about the worst case.":
        "但那说的是最坏的情况。<bookmark mark='a'/>我们把最难的那种随机谜题写成软件包，求解器的工作量陡然上升。二十个变量时遇到六次冲突，八十个变量时超过四百次。<bookmark mark='b'/>真实的软件包温和得多。大多数条件很宽松，最新的版本通常能用，冲突很少。Natalie Weizenbaum 为 Dart 写的 PubGrub，如今 Python 的 uv 也在用，它会从遇到的每次冲突里学习。没有解时，它还能用平常话告诉你为什么。<bookmark mark='c'/>Go 则把问题本身拿掉了。在那里，你只能要求“这个版本或更新”，得到的是能让所有人满意的最老的那个。这总能很快算出来。",
    "How hard is this in general? As hard as anything in the class called NP. Here's why.":
        "一般来说，这有多难？和 NP 这一类里的任何问题一样难。原因如下。<bookmark mark='a'/>拿一道逻辑谜题：一串子句，每条有三个条件，三个里至少要有一个成立。<bookmark mark='b'/>把它变成软件包。每个变量变成一个有两个版本的包，零和一。每条子句变成一个包，每个条件对应一个版本，而每个版本要求变量取让该条件成立的那个值。根要求每一条子句。<bookmark mark='c'/>如果能全部装上，每条子句就都找到了一个成立的条件，谜题也就解开了。反过来，谜题的任何一个解都给出一种安装方式。所以，判断一组包能否安装是 NP 完全的，Roberto Di Cosmo 和同事们在2006年证明了这一点。我们把这道谜题的包交给自己的求解器，它带回了一个解。",
    "All this works only if the hashes are honest.":
        "这一切只有在哈希诚实时才管用。<bookmark mark='a'/>所以，让每个任务在一间封闭的屋子里运行，它只看得见自己声明过的输入。这样，这些输入的哈希就涵盖了结果所依赖的一切。这叫封闭构建。<bookmark mark='b'/>可复现构建更进一步：同样的输入给出同样的输出，一位不差。所以它写出的文件里不能有时间，不能有你的文件夹名，也不能有任何随机排列的东西。<bookmark mark='c'/>Nix 把每个包存放在它全部输入的哈希之下。谷歌的 Bazel 把工作和缓存分摊到许多机器上。<bookmark mark='d'/>得到的不只是速度。如果构建可复现，任何人都能重新构建一个已发布的程序，核对是否一致，从而发现被人闯入过的构建机器。",
    "In 2018 three researchers showed that the whole zoo of build tools comes down to two choices.":
        "2018年，三位研究者证明，构建工具这座动物园归根到底只有两个选择。<bookmark mark='a'/>第一，顺序。你可以在开始之前就把任务排好。也可以先动手做一个，发现它还需要别的东西，就放到一边，先去做那个。第二，怎么知道一个任务得重做？可以标记它变了，可以像我们那样比较哈希，也可以把它产出的结果留下来。<bookmark mark='b'/>把结果也留下，按所有输入的哈希归档，就有了共享缓存。一台机器编译过的，别人直接下载就行。<bookmark mark='c'/>而电子表格就是一个构建工具。单元格是目标，公式是规则，有时它要算到一半，才知道一个单元格需要什么。",
    "Same as last time, but: which last time?":
        "“同上次，但是”：上次是哪一次？<bookmark mark='a'/>任何对象都可以写成相对于另一个对象的改动，所以要找到最佳选择，是一场巨大的搜索。git 走了捷径。<bookmark mark='b'/>它给对象排序，让同一个文件的各个版本挨在一起，大的在前。然后把每一个和它前面的十个比较，留下最小的改动。<bookmark mark='c'/>默认情况下，它不让链条超过五十，所以读任何对象，最多只要跟着走五十处改动。链条更长会更省空间，读起来也更慢。<bookmark mark='d'/>同样的包也在网络上传送。你拉取时，git 只发你没有的对象。",
    "How does git find that common ancestor among millions of commits?":
        "git 怎样在几百万个提交里找到那个共同祖先？<bookmark mark='a'/>它从两个分支同时往回走，先走最新的，把到过的每个提交涂上来路那一边的颜色。<bookmark mark='b'/>涂了两种颜色的提交就是共同祖先。比它更老的都标成过时，免得也被报告出来。只剩下过时的提交时，这趟路就走完了。<bookmark mark='c'/>所以代价取决于两个分支分开了多远，而不是历史有多长。从2018年起，有一个文件给每个提交存一个代数，让 git 能更早停下。<bookmark mark='d'/>同样走一趟，还能告诉你哪些提交这边有、那边没有，以及一次推送是不是只把分支往前移。",
    "Every merge needs to know what changed, and that turns out to be a question about the shortest path.":
        "每次合并都得知道改了什么，而这原来是一个最短路径的问题。<bookmark mark='a'/>把旧文本放在上边，新文本放在左侧。向右走一步，删掉旧文本的一个字母。向下走一步，插入新文本的一个字母。字母相同的地方，可以沿对角线免费滑过去。<bookmark mark='b'/>最小的改动，就是向右和向下步数最少的那条路。在 Eugene Myers 自己的例子里，是五处修改，留下四个字母。<bookmark mark='c'/>他1986年的方法先看不做修改能走多远，再看改一处、改两处。所以花的时间取决于差别有多大，而不只是文件有多大。一个文件的两个版本通常只差一点点，这正合我们的需要。",
    "To merge two branches, git first has to find that original. Every commit points back to its parents, so it can look.":
        "要合并两个分支，git 先得找到那份原稿。每个提交都指回它的父提交，所以可以一路找回去。<bookmark mark='a'/>它要找的提交在两边的历史里都有，而且不是某个更晚的共同提交的祖先。这叫合并基。<bookmark mark='b'/>通常只有一个。但在这段历史里，两个分支互相合并过，提交5和提交6有两个合并基，1和2，谁也不比谁更好。<bookmark mark='c'/>git 的办法是先把这两个合并成一份从未真正存在过的原稿，再以它为准去合并。从2021年起，它改用这个策略的新版本，叫 ort，做同样的事，快上许多倍。",
    "Nobody can remember a hash, so git adds a few labels that can move.":
        "没有人记得住哈希，所以 git 加了几个可以移动的标签。<bookmark mark='a'/>分支是一个小文件，里面写着一个提交的名字。你提交时，git 在旧提交之上写一个新提交，再把分支移过去。一个叫 HEAD 的标签说明你在哪个分支上。<bookmark mark='b'/>索引是正在拼装的下一个提交。添加一个文件，就是写下它的 blob，并在索引里记一笔。<bookmark mark='c'/>检出另一个提交，会把工作文件改成它的样子，而且只动有差别的那些。<bookmark mark='d'/>reflog 记着每个分支到过的所有地方。所以你以为弄丢了的提交其实还在，直到 git 清理掉没有任何东西指向的对象。",
    "Git keeps four kinds of object, each named by the hash of what's in it.":
        "git 保存四种对象，每一种都用内容的哈希来命名。<bookmark mark='a'/>blob 是一个文件的字节，别的什么也没有，连文件名都没有。tree 是一个目录：一串名字，每个指向一个 blob 或另一个 tree。commit 指向一个 tree，也就是那一刻的整个项目。它还保存着父提交、作者和一条说明。<bookmark mark='b'/>tag 则给某个提交一个长久的名字，通常带签名。<bookmark mark='c'/>什么都不会被覆盖。文件的新版本就是一个名字全新的 blob，旧的仍然留着。<bookmark mark='d'/>原来用的哈希是 SHA-1。2017年，研究者找到了 SHA-1 相同的两个文件，所以 git 一直在转向 SHA-256。",
    "In April 2005 the people who write Linux lost the tool that held their work together.":
        "2005年4月，编写 Linux 的人失去了把他们的工作拢在一起的工具。<bookmark mark='a'/>世界各地的程序员都在改同样的几百万行代码，一家公司曾让他们免费使用它的程序来记录这一切。后来它收回了许可。<bookmark mark='b'/>Linux 的创始人林纳斯·托瓦兹停下手头的工作，开始写一个替代品。<bookmark mark='c'/>几天之内，这个新工具就管起了自己的代码。几周之内，它管起了 Linux。<bookmark mark='d'/>他叫它 git。如今你用的大多数软件都存在里面。这么快造出来的东西，怎么能装下全世界的工作，又几乎从不丢失？",
    # ------------------------------------------------------------------ s01_hook
    "Version control is older than most of computing's habits.":
        "版本控制比计算领域的大多数习惯都要古老。<bookmark mark='a'/>在70年代和80年代，SCCS 和 RCS 一次只跟踪一个文件，要修改一个文件，就得先把它锁住。"
        "1990年的 CVS 在一台中央服务器上跟踪整个项目；2000年的 Subversion 让提交成为原子操作。<bookmark mark='b'/>从2002年起，Linux 内核使用 BitKeeper，"
        "这是一个专有的分布式系统，以免费许可证的方式提供。<bookmark mark='c'/>2005年4月，这份许可证被收回了。<bookmark mark='d'/>Linus Torvalds 开始写一个替代品。"
        "几天之内，它就能管理自己的源代码；几周之内，就能管理内核的源代码。他把它叫作 git。",
    "Git is simpler inside than its commands suggest, simple":
        "git 的内部比它的命令看上去要简单，简单到可以重新搭建一个。<bookmark mark='a'/>我们写了一个小小的对象存储，只有几十行，然后让它和真正的 git 用同样的作者和时间，记录同样的三个文件。"
        "<bookmark mark='b'/>每一个名字都完全相同：三个文件、目录树，以及那次提交。每个对象的名字就是它内容的哈希值，也就是第29部分的 SHA-1，所以无论在哪里，"
        "任何一份 git 对同样的历史都会算出同样的名字。这一部分要打开每一次修改都必须经过的三台机器：版本控制、构建，以及包管理器。",
    "This is Part 41 of Computer Science, Built. <bookmark":
        "这是计算机科学，从零搭建，第41部分。<bookmark mark='a'/>我们会看到，git 其实是一张由哈希构成的默克尔图（Merkle graph）；合并是一次三方比较，而用 bisect 二分查找，正是二分搜索；"
        "构建系统是在一张图上进行的增量计算；而选择包的版本，和可满足性问题一样难。我们还会跟着一次修改，经过合并队列和金丝雀发布，一直走到使用它的人手中。一路上，我们会测量这个代码库自己的历史："
        "它的一个文件的40个版本、它的1万7千个对象，以及它的每个模块能触及的测试。因为制作这个系列的工具本身，就是这一部分所讲内容的最好标本。",
    # ------------------------------------------------------------------ s02_objects
    "Chapter one. Git's objects.":
        "第一章：git 的对象。",
    "Git stores four kinds of object, each named by the hash of":
        "git 存储四种对象，每一种都以它内容的哈希值命名。<bookmark mark='a'/>blob（数据块）就是一个文件的字节，除此之外什么都没有，连文件名都没有。tree（树）是一个目录：其中每个条目，"
        "都记录它的模式、它的名字，以及它所指向的对象的名字。commit（提交）指定一棵树，也就是整个项目的快照，再加上它的父提交、作者和一条消息。<bookmark mark='b'/>而 tag（标签）指定一个提交，"
        "通常还带着一个签名。<bookmark mark='c'/>任何东西都不会被覆盖。一个文件的新版本，就是一个有新名字的新 blob；旧的那个依然保留。<bookmark mark='d'/>哈希函数原本是 SHA-1；"
        "自从研究者在2017年做出了一次实用的 SHA-1 碰撞，git 就一直在向 SHA-256 迁移。",
    "Because every name is a hash of contents that include other":
        "因为每个名字都是内容的哈希，而这些内容里又包含别的名字，所以这些对象构成一张默克尔图，也就是 Ralph Merkle 的哈希树，第39部分的反熵用过它。<bookmark mark='a'/>这是我们的小项目："
        "一个提交、它的树，下面是各个文件和子目录。<bookmark mark='b'/>改动一个文件里的一行。它的 blob 得到一个新名字；列出它的那棵树也是，再上面那棵树也是，还有根，还有提交。其他一切都保留原来的名字，"
        "在两个快照之间共享，而不是复制。<bookmark mark='c'/>这有两个后果。一个提交的名字，为整个项目的每一个字节和它的全部历史作担保：改动任何东西，名字就会变。而且比较两个快照很快：名字相同就意味着子树相同，"
        "所以 git 直接跳过它们，不用往里看。",
    "Hashes are not names people can use, so git adds a thin":
        "哈希不是人能用的名字，所以 git 在上面加了薄薄一层可变的指针。<bookmark mark='a'/>一个分支就是一个小文件，里面装着一个提交的名字。提交时，git 写入一个新提交，它的父提交是旧的那个，"
        "然后把分支移到新提交上。HEAD 记录你当前在哪个分支上。<bookmark mark='b'/>索引（index）是下一个提交的树，正在组装之中：添加一个文件，就是写入它的 blob，并在索引里记下它。"
        "<bookmark mark='c'/>检出另一个提交，会改写工作区的文件，让它们和那个提交的树一致，只触及名字不同的路径。<bookmark mark='d'/>而 reflog 记录了每个分支曾经到过的每一个位置，"
        "所以一个你以为丢掉的提交，其实还在那里，凭名字就能找到，直到垃圾回收把没有任何东西指向的对象删掉为止。",
    "Content addressing gives integrity checking for free.":
        "内容寻址免费带来了完整性校验。<bookmark mark='a'/>我们存了一个文件，然后像一块出故障的磁盘那样，翻转了其中的一个比特：novels 变成了 novdls。请求这个对象时，"
        "我们的存储会把读到的内容重新算一遍哈希，得到一个完全不同的名字，于是拒绝返回。<bookmark mark='b'/>没有任何磁盘、网络或恶意服务器，能在同一个名字下给你不同的内容，"
        "而 git fsck 正是这样检查每一个对象的。<bookmark mark='c'/>它也让签名变得廉价：给一个提交的哈希签名，就为它下面的整段历史作了担保。"
        "<bookmark mark='d'/>这一切都取决于哈希函数。2017年，研究者公布了两个不同的 PDF 文件，它们的 SHA-1 相同，大约花了2的63次方次计算。git 现在能检测出这种攻击的特征，"
        "并且支持用 SHA-256 做哈希的仓库。",
    "Most of git's confusing commands become simple once you see":
        "git 的大多数令人困惑的命令，一旦你看清它维护的三棵树，就变得简单了。<bookmark mark='a'/>HEAD 是上一次提交的树。索引是下一次提交，正在组装之中。"
        "工作区（working tree）是你实际编辑的文件。add 把一个文件从工作区复制到索引里；commit 把索引变成一个新提交，并移动 HEAD。<bookmark mark='b'/>status 两两比较它们："
        "哪些已经暂存，哪些改动了但还没有暂存；哈希一致的文件直接跳过，根本不读。<bookmark mark='c'/>而 reset，人们最害怕的那个命令，会移动 HEAD，然后覆盖另外两棵树中的零棵、一棵或两棵，"
        "取决于它是 soft、mixed 还是 hard。",
    # ------------------------------------------------------------------ s03_merge
    "Chapter two. Merging and bisecting.":
        "第二章：合并与二分查找。",
    "History is a directed acyclic graph: every commit points to":
        "历史是一张有向无环图：每个提交都指向它的父提交。要合并两个分支，git 首先要找到它们是在哪里分开的。<bookmark mark='a'/>合并基（merge base）是一个最佳公共祖先：两个分支都包含它，"
        "而且它不是另一个这样的提交的祖先。这就是第18部分的最近公共祖先，推广到了图上。<bookmark mark='b'/>通常只有一个。但在这段历史里，每个分支都合并过对方，形成交叉合并（criss-cross），"
        "于是提交5和提交6有两个合并基，1和2，谁也不比谁更好。<bookmark mark='c'/>git 的 recursive 策略先把两个合并基合并成一个虚拟祖先，再以它为基准进行合并。"
        "2021年起取代它的策略叫 ort，做的是同样的事，但快了很多倍。",
    "With a merge base in hand, the merge itself compares three":
        "有了合并基，合并本身就是比较三个版本。<bookmark mark='a'/>这里是一个基准版本和两个分支：我们这边把单词改成了小写；他们那边把20改成了10。"
        "<bookmark mark='b'/>用第21部分的 Myers 算法，分别比较基准和每一边的差异。只在一边改动的区域，取那一边的版本；两边改得完全一样的区域，只取一次。我们的合并保留了两处改动，不需要任何人介入。"
        "<bookmark mark='c'/>但如果他们那边也改写了第2行，而且改法不同，就没有任何规则能做出选择，git 会把两个版本都写在冲突标记之间，留给人来解决。如果没有基准版本，两方比较根本无法判断，"
        "到底是哪一边改动了什么。",
    "There are two ways to bring a branch up to date. <bookmark":
        "让一个分支跟上最新进度，有两种方式。<bookmark mark='a'/>合并提交有两个父提交，按实际发生的样子记录历史，连同所有分支。"
        "<bookmark mark='b'/>变基（rebase）则是把这个分支的每一个差异，重新应用到新的主线之上，生成名字全新的新提交，得到一条笔直的历史。"
        "<bookmark mark='c'/>cherry-pick 把单个提交的差异应用到别处。因为改写会改变名字，唯一的规则是：永远不要对别人已经拿到的提交做变基。否则他们那份历史引用的提交，在你这里已经不存在了。",
    "History also answers the question every developer eventually":
        "历史还能回答每个开发者迟早都会问的问题：这是什么时候坏的？<bookmark mark='a'/>把一个旧提交标记为好，把当前提交标记为坏。git 检出正中间的那个提交；你测试它，说好还是坏；范围就减半。"
        "<bookmark mark='b'/>在1000个提交里，引入这个 bug 的那一个，只需10次测试就能找到。<bookmark mark='c'/>这就是第16部分的二分查找：100万个提交也只需要20次。"
        "给它一个判断好坏的脚本，git bisect 就能自己完成整个搜索。有了合并，历史就是一张图而不是一条线，git 会挑选那个能把剩余候选分得最均匀的提交。",
    "Every merge rests on a diff, and Part 21 showed what a diff":
        "每一次合并都建立在一次差异比较（diff）之上，而第21部分已经说明了 diff 是什么：一条最短路径。<bookmark mark='a'/>把旧文本沿顶部排开，新文本沿侧边排下。向右走删除旧文本的一个字母；"
        "向下走插入新文本的一个字母；在字母相同的地方，沿对角线走就保留它，不花任何代价。<bookmark mark='b'/>最短编辑脚本，就是横向和纵向步数最少的那条路径。对于 Eugene Myers 自己举的例子，"
        "它需要5次编辑，保留4个字母。<bookmark mark='c'/>他在1986年提出的算法，按路径用掉的编辑次数依次探索，每条路径只保留它能到达的最远点，所以运行时间随差异的大小增长，而不是随文件的大小增长。"
        "由于一个文件的各个版本通常只差一点点，这恰恰是最要紧的情形。",
    "How does git find merge bases quickly in a history of":
        "在一段有数百万个提交的历史里，git 怎样快速找到合并基？<bookmark mark='a'/>它从两个提交同时往回走，最新的先走，给它到达的每个提交涂上颜色，标明是哪一边或哪两边到达了它。"
        "<bookmark mark='b'/>被两边都涂过的提交，就是一个公共祖先。它自己的祖先会被涂成“过时”，这样它们就不会也被报告出来；当只剩下过时的提交时，遍历就停止。"
        "<bookmark mark='c'/>代价取决于两个分支分开了多远，而不是历史有多长。从2018年起，一个存储世代编号（generation number）的 commit-graph 文件，让 git 能更早停下来。"
        "<bookmark mark='d'/>同样的遍历，还能回答一个分支有哪些另一个分支没有的提交，以及一次推送是否只是把分支往前移。",
    "When a merge does conflict, someone has to decide. <bookmark":
        "当合并确实发生冲突时，总得有人来做决定。<bookmark mark='a'/>冲突是一个只有人、或者测试，才能回答的问题：两种意图的哪一种组合才是正确的？<bookmark mark='b'/>git 至少能避免问两次。"
        "它的 rerere 功能，也就是“重用已记录的解决方案”，会记住你是怎样解决一个冲突的，以冲突两边的哈希为键；当同一个冲突再次出现时，就重放这个答案，一个分支被反复变基时，就会这样。"
        "<bookmark mark='c'/>解决之后，要构建并测试结果：一次没有文本冲突的合并，仍然可能是错的，前沿一章会说明这一点。<bookmark mark='d'/>而代价最小的冲突，是从来不会发生的冲突，"
        "因为改动都很小，而且合并得很频繁。",
    # ------------------------------------------------------------ s04_storage
    "Chapter three. Storing history.":
        "第三章：存储历史。",
    "If every version of every file is a whole object, history":
        "如果每个文件的每个版本都是一个完整的对象，历史应该会大得惊人。<bookmark mark='a'/>在我们写这一部分时，这个仓库的教学大纲已经提交了46次，增长到300 KB。整份存储，即使压缩过，"
        "这些版本也要占将近5 MB。<bookmark mark='b'/>如果存成与前一个版本的差异，只要170 KB：小了将近30倍。<bookmark mark='c'/>git 打包对象时就是这样做的：它找出相似的对象，"
        "往往是同一路径的不同版本，除了一个之外，把其余的都存成增量（delta），也就是复制指令加上新字节，这和第21部分的 diff 是同一个想法；这些增量组成深度有上限的链，所以读取任何一个版本都依然很快。对象打包之后，"
        "名字并不改变：内容寻址描述的是一个对象是什么，而打包只是关于如何存储它的一个决定，每当 git 找到更好的方案，就会重新决定。",
    "How much code can one history hold? <bookmark mark='a'/> In":
        "一段历史能容纳多少代码？<bookmark mark='a'/>2016年，Rachel Potvin 和 Josh Levenberg 介绍了 Google 的单一代码库（monorepo）："
        "公司的大部分代码都放在同一个仓库里，大约20亿行、86 TB，由大约25000名工程师修改，运行在一个名叫 Piper 的定制系统上。<bookmark mark='b'/>一个仓库意味着所有东西只有一个版本，"
        "跨项目的修改也是原子的；它需要单靠 git 提供不了的工具，还需要只重做变化部分的构建。<bookmark mark='c'/>另一种做法是许多个仓库，让每个项目拥有自己的历史和发布，"
        "代价是要做本部分依赖一章里讲的那种版本管理。<bookmark mark='d'/>git 本身也发展出了应对规模的工具：浅克隆（shallow clone）只获取最近的历史，部分克隆（partial clone）"
        "按需获取文件内容，稀疏检出（sparse checkout）只把一部分目录展开出来。",
    "Git's model is not the only possible one. <bookmark":
        "git 的模型并不是唯一可能的模型。<bookmark mark='a'/>git 存储快照，在你需要的时候才计算差异。<bookmark mark='b'/>基于补丁的系统，比如2003年的 Darcs，"
        "以及现在的 Pijul，存储的是变更本身，并推理两个补丁何时可交换，也就是说，按任意顺序应用它们，结果都一样。这样一来，拣选（cherry-pick）是精确的，"
        "合并的结果也永远不取决于各个分支被合并的顺序。<bookmark mark='c'/>Pijul 把文件表示为一张由行构成的图，在其中，冲突是一种完全合法的状态，先记录下来，"
        "之后再由另一个补丁解决。<bookmark mark='d'/>而对于那些合并可以做到无冲突的数据，第39部分的 CRDT 提供了一种版本控制，在其中合并根本不需要人来参与。",
    "How much does history cost in practice? We asked this":
        "实践中，历史要花多少成本？我们问了这个仓库。<bookmark mark='a'/>第一个月之后：1300次提交，18000个对象。最新的文件大约占60 MB。曾经提交过的每个文件的每个版本，是它的九倍。而打包后放在磁盘上，"
        "整段历史只占30 MB。<bookmark mark='b'/>只有一份普通拷贝的一半：经常改动的文件，比如教学大纲和翻译表，几乎全是重复，而增量只把重复的内容存一次。<bookmark mark='c'/>"
        "对于历史远远大于任何一份快照的仓库，浅克隆只获取最新的一次提交，部分克隆则把每个文件的内容推迟到真正有东西读取它时才获取。",
    "Which object should each delta be taken against? <bookmark":
        "每个增量应该相对于哪个对象来计算？<bookmark mark='a'/>任何对象都可以作为任何其他对象的基准，所以最优的打包是一个搜索问题，而 git 用的是一种启发式方法。<bookmark mark='b'/>"
        "它把对象按类型排序，再按路径末尾的哈希排序，让同一个文件的各个版本挨在一起，然后按大小排序，最大的在前；接着把每个对象与它前面的10个对象逐一尝试，这就是它的窗口，"
        "并保留最小的那个增量。<bookmark mark='c'/>链的深度有上限，默认是50，所以读取任何对象最多应用50个增量：链越深，磁盘上越小，读取也越慢。<bookmark mark='d'/>"
        "同样的包也在网络上传输。一次 fetch 只发送对方缺少的对象，这些对象是用合并一章里的那种遍历找出来的。",
    # ------------------------------------------------------------- s05_builds
    "Chapter four. Build systems.":
        "第四章：构建系统。",
    "Stuart Feldman wrote Make at Bell Labs in 1976, the story":
        "据说，1976年，Stuart Feldman 在贝尔实验室写出了 Make，起因是一位同事花了一上午调试一个程序，而那个程序其实只是没有被重新编译。<bookmark mark='a'/>"
        "一个 makefile 列出若干目标、每个目标需要的文件，以及生成它的命令。这些合在一起，构成一个有向无环图。<bookmark mark='b'/>Make 按拓扑顺序遍历它，也就是第18部分的算法，"
        "让每个目标都在它所需要的东西之后构建；并且只有当某个前提文件比目标更新时，才重新构建这个目标。",
    "Modification times are a guess about content, and the guess":
        "修改时间是对内容的一种猜测，而这个猜测常常是错的。我们把两种构建系统都实现了，用在一个有200个源文件和20个头文件的项目上。<bookmark mark='a'/>在一个源文件里改一行注释。Make 会重新编译它，"
        "然后重新链接库、重新运行测试，尽管编译出来的目标文件逐字节完全相同。一个记住每个输入的哈希、并在重建后的输出没有变化时就停下的构建，只重新编译一个文件，然后就停下。<bookmark mark='b'/>"
        "对一个被39个文件使用的头文件做真正的修改，两者重建的都是同样的41个目标。<bookmark mark='c'/>但如果重新检出这个项目，每个文件都会得到新的时间、相同的内容：Make 会重建全部202个目标，"
        "而基于哈希的构建一个也不重建。",
    "In 2018 Andrey Mokhov, Neil Mitchell and Simon Peyton Jones":
        "2018年，Andrey Mokhov、Neil Mitchell 和 Simon Peyton Jones 证明，形形色色的构建系统都来自两个相互独立的选择。<bookmark mark='a'/>"
        "调度器决定以什么顺序访问任务：按拓扑顺序；或者先启动一个任务，当它发现一个没有声明过的依赖时，再重启它或挂起它。重建器决定一个任务是否必须再次运行：用脏位，用像我们这样的验证轨迹（verifying trace），"
        "或者用构造轨迹（constructive trace）。<bookmark mark='b'/>构造轨迹把输出也存起来，以输入的哈希为键，这就把构建变成了一个共享缓存：在一台机器上编译好的文件，"
        "其他所有人都直接下载。<bookmark mark='c'/>而 Excel 也是一个构建系统：单元格是目标，公式是规则，而依赖关系只有在计算过程中才会被发现。",
    "Independent tasks can be built at the same time. <bookmark":
        "相互独立的任务可以同时构建。<bookmark mark='a'/>我们项目的一次全新构建，有200次编译，每次大约1秒，然后是8秒的链接和20秒的测试：总共235秒的工作量，而最长的一条链，也就是跨度（span），"
        "是34秒。<bookmark mark='b'/>第10部分的界限说，在 P 个工作者上所需的时间，介于“工作量除以 P”与跨度两者中较大的那个，和它们的和之间。<bookmark mark='c'/>"
        "一个工作者要花满235秒；8个工作者要54秒；超过32个，就再也没有改进了，因为链接和测试无法拆分。要让构建越过这一点继续加速，就得让关键路径本身变短。",
    "Hash-based building only works if the hashes are honest.":
        "基于哈希的构建，只有在哈希诚实的时候才行得通。<bookmark mark='a'/>封闭构建（hermetic build）让每个任务都在一个沙箱里运行，沙箱只能看到它声明过的输入，"
        "这样这些输入的哈希才真正涵盖了结果所依赖的一切。<bookmark mark='b'/>可重现构建（reproducible build）用相同的输入产生逐位相同的输出，这意味着要从它写出的文件里清除时间戳、"
        "绝对路径和随机顺序。<bookmark mark='c'/>Eelco Dolstra 的 Nix 把每个软件包存放在它全部输入的哈希之下；"
        "Google 的 Bazel 把执行和缓存分布到多台机器上。<bookmark mark='d'/>好处不只是速度：如果构建是可重现的，任何人都可以重新构建一个已发布的程序，检查它是否一致，"
        "这可以防范构建机器已被攻破的情况。",
    "We added constructive traces to our build engine: a cache":
        "我们给自己的构建引擎加上了构造轨迹：一个在机器之间共享的缓存，把每个输出存放在任务及其全部输入的哈希之下。<bookmark mark='a'/>机器 A 从零开始构建这个项目：202个任务。机器 B 检出同一个提交："
        "它什么都不运行，直接下载全部202个输出。A 修改了一个头文件，重建受影响的41个目标；B 拉取这个修改，下载这41个。<bookmark mark='b'/>一个团队里，每样不同的东西只构建一次，其他每位工程师、"
        "每台 CI 机器，都从第一个人停下的地方开始。<bookmark mark='c'/>代价是纪律：一个读取了未声明输入的任务，可能会把错误的输出放进缓存，然后所有人的构建就都错了。",
    "One famous mistake shows what a build needs. <bookmark":
        "一个著名的错误，揭示了构建需要什么。<bookmark mark='a'/>大型项目过去常常在每个目录里各运行一个单独的 Make，"
        "每个 Make 只看得到依赖图中属于自己的那一部分。<bookmark mark='b'/>1997年，Peter Miller 解释了这为什么会失败：跨目录的依赖是看不见的，所以构建要么是错的，留下过时的东西；"
        "要么是慢的，为了保险起见什么都重建。<bookmark mark='c'/>解决办法是把整张图交给一个工具：一次构建能有多正确，取决于它能看见多少依赖。<bookmark mark='d'/>现代的构建文件，"
        "包括 Bazel 的，在每个目录里声明小的目标，但由一个工具在做任何事情之前，把它们全部加载进同一张图。",
    "Here is the idea of a minimal rebuild on a project small":
        "下面在一个小到可以画出来的项目上演示最小重建的想法：12个源文件、4个头文件、12个目标文件、一个库和一份测试报告。<bookmark mark='a'/>修改一个头文件。<bookmark mark='b'/>"
        "必须重建的目标，恰好就是沿着图的边从它出发能到达的那些：源文件包含了它的6个目标文件，然后是库和测试。其他每个目标记录下的输入仍然匹配，所以直接跳过，不再看第二遍。<bookmark mark='c'/>这个可达集合，"
        "就是任何正确的构建系统所能做到的最少工作量；它也正是测试选择在导入关系上算出的那个集合：同一个想法，用了两次。",
    "Nix takes content addressing all the way. <bookmark":
        "Nix 把内容寻址贯彻到了底。<bookmark mark='a'/>一个软件包由构建它时用到的每一个输入来描述：它的源代码、确切的编译器、确切的库、编译选项。<bookmark mark='b'/>"
        "它被安装在一个以所有这些输入的哈希命名的目录下。改动一个选项，就得到一个不同的名字、一个不同的软件包，和第一个并排安装在一起。<bookmark mark='c'/>名字相同的两次构建就是同一次构建，"
        "任何东西的两个版本都可以共存，所以菱形问题在这里也消失了；而升级就是安装新的路径、再切换一个指针，这也正是回滚的方式：再切换一次。",
    # --------------------------------------------------------------- s06_deps
    "Chapter five. Dependencies.":
        "第五章：依赖。",
    "Programs depend on packages, and packages on other packages,":
        "程序依赖软件包，软件包又依赖其他软件包，每个软件包都发布了许多版本。<bookmark mark='a'/>语义化版本把发布编号为主版本、次版本、补丁版本，"
        "而约束说明一个软件包预期能与哪些发布配合使用。<bookmark mark='b'/>这里，一个应用需要 A 和 B。A 需要 C 版本2或更高；B 版本1.0需要低于2的 C。没有哪一个 C 能同时满足两者，"
        "而每个软件包只能安装一个版本：这就是菱形。<bookmark mark='c'/>解析器会回溯：B 1.1允许 C 2，于是一切都对上了。<bookmark mark='d'/>锁文件（lockfile）记录下这个答案，"
        "这样每台机器、每次构建都会安装完全相同的版本，直到有人要求更新。",
    "How hard is this in general? As hard as anything in Part 26.":
        "一般情况下这有多难？和第26部分里的任何问题一样难。<bookmark mark='a'/>取任意一个由三变量子句构成的公式。<bookmark mark='b'/>为每个变量发布一个软件包，有两个版本，0和1。"
        "为每个子句发布一个软件包，每个文字对应一个版本，并让版本 k 依赖那个变量软件包中能使文字 k 为真的那个取值。最后，让根依赖每一个子句软件包，任何版本都行。<bookmark mark='c'/>一个一致的安装方案，"
        "会在每个子句里选出一个被变量的取值变为真的文字：它就是一个满足赋值，而每个满足赋值也都给出一个这样的安装方案。所以，判定一组软件包能否安装是 NP 完全的，"
        "Roberto Di Cosmo 和同事在2006年证明了这一点。我们的解析器拿到这个公式对应的软件包后，返回了一个满足它的赋值。",
    "NP-completeness is about the worst case. <bookmark":
        "NP 完全性说的是最坏情况。<bookmark mark='a'/>把随机的困难公式写成软件包，取第26部分的阈值，每个变量4.26个子句，我们的 CDCL 求解器的工作量就急剧攀升：20个变量时6次冲突，"
        "80个变量时超过400次。<bookmark mark='b'/>真实的软件包世界要友好得多：大多数约束都很宽松，最新版本通常能用，冲突很少见。"
        "Natalie Weizenbaum 的 PubGrub 是为 Dart 写的，现在 Python 的 uv 也在用，它像 CDCL 一样从每次冲突中学习，"
        "还能用平白的话解释为什么不存在解。<bookmark mark='c'/>Go 选择的是干脆消除这个问题。它的最小版本选择只允许下界，并取满足所有下界的最旧版本，这可以在多项式时间内算出。",
    "Every dependency is code written by strangers that runs with":
        "每个依赖都是陌生人写的代码，以你的程序的权限运行。<bookmark mark='a'/>2018年，流行的 event-stream 软件包的一位新维护者，加入了试图窃取加密货币钱包的代码。2020年，"
        "攻破了 SolarWinds 构建系统的攻击者，在一个已签名的更新里夹带了后门。2024年，又出了 xz。<bookmark mark='b'/>防御手段有：对发布和提交的签名；软件物料清单（SBOM），"
        "列出一次构建里包含的一切；以及 SLSA 等级，用来评定产生一次构建的过程有多可信。<bookmark mark='c'/>可重现构建让独立的各方能拿二进制文件和源代码对照检查，而第61部分会回到一个更深的问题："
        "究竟如何信任软件。<bookmark mark='d'/>供应商化（vendoring），也就是把依赖复制进你自己的仓库，是用更新的便利换取控制权。",
    "Ecosystems answer the diamond differently. <bookmark":
        "不同的生态系统对菱形问题给出了不同的回答。<bookmark mark='a'/>JavaScript 的 npm 允许同一个软件包的多个版本共存，每个版本嵌套在需要它的软件包之下。菱形消失了，"
        "而一个普通的应用要安装成千上万个软件包。<bookmark mark='b'/>Python 的 pip 和大多数操作系统的包管理器，每个软件包只允许一个版本，这让安装保持小巧，"
        "也把我们刚才看到的解析问题带了回来。<bookmark mark='c'/>小软件包会造成长链。2016年3月，一个只有11行、名叫 left-pad 的 npm 软件包被作者撤下，整个行业里依赖它的构建，"
        "往往在不知情的情况下，几小时之内纷纷失败。<bookmark mark='d'/>如今，锁文件会记录每个软件包内容的哈希，这又是第1章的想法，这样一个名字加版本号就永远不会悄无声息地变成另一份代码。",
    "Here is what a simple resolver does on the diamond, step by":
        "下面一步一步地看，一个简单的解析器在菱形上做了什么。<bookmark mark='a'/>它按顺序处理各项需求，对每一项尝试允许范围内的最新版本：应用，A 版本1，B 版本1.1，然后是 C 版本3，也就是最新的那个。"
        "<bookmark mark='b'/>但 B 1.1只允许 C 最高到2：冲突。解析器撤销对 C 的选择，尝试下一个版本，2，它满足所有人。<bookmark mark='c'/>这种最新优先的深度优先搜索，"
        "在最坏情况下是指数级的，正如那个归约所预示的；而在约束宽松时很快。CDCL 和 PubGrub 加入了学习：一个组合一旦失败过，就再也不会被尝试。",
    "Semantic versioning is a promise, and promises can be":
        "语义化版本是一个承诺，而承诺是可以检验的。<bookmark mark='a'/>这个承诺是：在同一个主版本之内升级，永远不会让你出问题。<bookmark mark='b'/>"
        "Steven Raemaekers 和同事比较了 Java 的 Maven 仓库里相继发布的版本，发现大约三分之一的发布至少包含一处破坏性变更，次版本和补丁版本也不例外。<bookmark mark='c'/>"
        "而第40部分的 Hyrum 定律意味着，即使是一次真正的 bug 修复，也会破坏某个依赖这个 bug 的人。<bookmark mark='d'/>所以锁文件固定确切的版本，升级要经过测试，"
        "有些生态系统还会机械地检验这个承诺：Elm 拒绝发布版本号低估了 API 变化的发布，Rust 也有做同样比较的工具。",
    "Drawn out, the reduction looks like any package graph.":
        "画出来，这个归约看起来就和任何软件包图一样。<bookmark mark='a'/>最上面，根依赖每一个子句软件包。每个子句软件包为每个文字提供一个版本，而这些版本中的每一个，"
        "都依赖某一个变量软件包的某一个版本。<bookmark mark='b'/>解析器的答案为每个软件包选出一个版本，这里用绿色标出。沿着被选中的箭头往下走，每个变量都恰好得到一个值，而每个子句都有一个被这个值变为真的文字。"
        "安装这些软件包和满足这个公式是同一个问题，只是用两种记法写出来。",
# ------------------------------------------------------------------ s07_ci
"Chapter six. Continuous integration.":
    "第六章：持续集成。",
"Continuous integration means merging into the main line at":
    "持续集成，是指至少每天合并进主线一次，而且每一项变更都经过测试。工程师有好几百人时，逐个单独测试每项变更太慢；而把它们分开测试，又会让两项各自都能通过的变更，合在一起把主线弄坏。"
    "<bookmark mark='a'/>合并队列按顺序测试变更，每一项都叠在排在它前面的所有变更之上，并且成批地测试。如果一批通过，整批都合入。如果没通过，队列就对这一批做二分，"
    "找出有问题的变更，把其余的合入。<bookmark mark='b'/>一批 b 项变更全部通过的概率，是 1 减 p 的 b 次方。我们模拟了2万项变更。当100项变更里有1项有问题时，"
    "64项一批，每项变更只需要八分之一次测试运行。当10项里有1项有问题时，大批次几乎总会失败，最好的批次大小大约是4。<bookmark mark='c'/>无论哪种情况，"
    "只有经过测试的组合才会合入，所以主线始终保持绿色。Uber 的 SubmitQueue，还有 GitHub 和 GitLab 的合并队列，就是这样让每天成千上万项变更通过的。"
    "Uber 的系统走得更远：它根据一项变更的历史，预测它失败的可能性有多大，让有风险的变更单独测试，安全的变更大批一起测试。这就是本部分结尾的研究题。",
"The other way to make testing affordable is to run only the":
    "让测试负担得起的另一种办法，是只运行一项变更可能影响到的测试。<bookmark mark='a'/>在这个代码库的导入图上，也就是我们在第40部分测量过的那张图，"
    "从被修改的模块出发，反向往回走：所有直接或间接导入它的模块，行为都可能改变，其余的都不可能。<bookmark mark='b'/>修改我们 KWIC 实验背后的那个模块，"
    "必须运行的测试文件只有1个。修改 Pebble 的汇编器，要运行200个测试模块中的22个。修改旁白引擎，它在第40部分里和库的根模块困在同一个循环里，这项变更会波及将近2000个模块、71个测试文件。"
    "<bookmark mark='c'/>Google 的测试平台和 Bazel 在巨大的规模上做这件事。一张精确的依赖图，加上一个没有多余循环的架构，才让测试每一项变更变得负担得起。",
"Merge queues serve a way of working. <bookmark mark='a'/> In":
    "合并队列服务于一种工作方式。<bookmark mark='a'/>在基于主干的开发中，每个人都提交到同一条主线上，变更很小，至少每天一次，分支只存活几个小时，"
    "而不是几个星期。第40部分的模拟说明了原因：每周工作量里的冲突数，随着分支的存活时间增长。<bookmark mark='b'/>快的测试在变更合入之前运行。更慢、范围更广的测试在合入之后，"
    "在合并后的结果上运行；当它们失败时，就把失败二分到导致它的那项变更上。<bookmark mark='c'/>不稳定的测试威胁着这一切。一个有1000个测试的测试套件，"
    "如果每个测试都独立地有1%的概率随机失败，那几乎每次运行都会在某处失败，人们就学会了无视红色。这些测试必须被隔离并修好，绝不能让它们阻塞合入。<bookmark mark='d'/>还有，"
    "未完成的功能要关闭着发布，藏在开关后面，而不是一直待在长期分支上。",
"How much does selection save in this repository? <bookmark":
    "在这个代码库里，测试选择能省下多少？<bookmark mark='a'/>我们在想象中依次修改库里的每一个模块，数出可能受影响的测试模块。<bookmark mark='b'/>对中位数的那个模块来说，"
    "是1%的测试。平均下来不到5%，而且五分之四的模块比这还少。即使是位于一切根部的模块，也只波及大约三分之一。<bookmark mark='c'/>这种节省，"
    "建立在这张图正确的基础上：一个图看不见的依赖，比如运行时读取的文件，或者由字符串计算出来的导入，就意味着一个本该运行却没有运行的测试。",
# ------------------------------------------------------------------ s08_delivery
"Chapter seven. Continuous delivery.":
    "第七章：持续交付。",
"A merged change is not yet running for anyone. Delivering it":
    "一项已经合并的变更，还没有为任何人运行。安全地交付它，意味着永远不把一切押在某一个时刻上。<bookmark mark='a'/>蓝绿部署让新版本和旧版本并排运行，"
    "一次性切换流量，同时让旧版本随时准备好切回去。<bookmark mark='b'/>金丝雀发布，得名于矿工带下井用来检测毒气的金丝雀，它把一小部分流量发给新版本，"
    "再把它和旧版本作比较。<bookmark mark='c'/>渐进式发布分阶段扩大这个比例：1%、5%、25%、全部，在任何阶段都能自动回滚。<bookmark mark='d'/>而功能开关让新代码关闭着发布，"
    "以后再为一部分用户打开，这样，部署代码和发布功能就成了两个独立的决定。",
"How big must a canary be? It is a question of statistics.":
    "金丝雀需要多大？这是一个统计学问题。<bookmark mark='a'/>假设旧版本每1000个请求失败1个，而一个有问题的新版本每1000个失败2个：频率是两倍，"
    "但仍然很少见。用一个标准的比例检验来比较两者，允许每100次有1次误报。<bookmark mark='b'/>如果两边各有1000个请求，这个坏版本几乎永远发现不了："
    "一两次失败，跟噪声根本分不开。有3000个时，7%的情况能发现；有3万个时，是80%。<bookmark mark='c'/>罕见的失败需要大量流量才能看出来，"
    "这就是为什么金丝雀要运行好几个小时，也是为什么第44部分把这些比较当作实验来对待，并做统计功效计算。",
"The hardest changes to deliver are changes to stored data,":
    "最难交付的变更，是对存储数据的变更，因为在发布过程中，新旧两个版本的代码会并排运行，访问同一个数据库。<bookmark mark='a'/>所以数据库模式的变更，"
    "要分扩展和收缩几步来做。添加新列。让代码同时写旧列和新列。把旧的行复制过去。把读取切换到新列。直到这时，当再也没有东西读旧列时，才把它删掉。<bookmark mark='b'/>每一步都单独部署、单独验证，"
    "而且都可以撤销；只有最后一步会销毁东西，而它运行的时候，已经没有人需要它所销毁的东西了。",
"Follow one change through all of it: a single line in the":
    "跟着一项变更走完全程：那项任务的单词计数器里的一行代码。<bookmark mark='a'/>它变成一次提交，也就是 Merkle 图里的一个新节点，它的名字为整段历史作担保。"
    "有人评审它。合并队列把它叠在排在前面的所有变更之上进行测试。构建系统只重新编译它的哈希所触及的部分，其余的从缓存中取。金丝雀在真实流量上把它和旧版本作比较，发布范围一步步扩大。"
    "<bookmark mark='b'/>在每一个阶段，问题都是构建系统问过的那个：我们最少需要重做多少，又怎么知道可以停下来了？",
"Delivery failures can be very expensive. <bookmark":
    "交付失败的代价可能非常高。<bookmark mark='a'/>2012年8月1日，Knight Capital 部署了新的交易代码，这份代码复用了一个旧的功能开关。"
    "它的8台服务器中有1台没有收到新代码，于是在那台服务器上，这个开关打开了一个已经废弃了9年的函数。<bookmark mark='b'/>在45分钟里，它发出了数百万笔意料之外的订单，"
    "损失了大约4.4亿美元；几天之内，这家公司就不得不靠别人救助。<bookmark mark='c'/>教训就是本部分讲的那些：把同一个制品部署到所有地方，并验证它确实到达了；"
    "删除死代码和退役的开关；逐步发布；并保留一种自动停止的办法。<bookmark mark='d'/>开关是一种债务：每多一个开关，代码可能处于的状态就翻一倍，所以必须跟踪它们，"
    "并在发布完成后把它们删掉。",
"When a release goes wrong, there are two ways out. <bookmark":
    "当一次发布出了问题，有两条出路。<bookmark mark='a'/>回滚，就是回到上一个好的版本。它又快又安全，前提是这次发布没有改动任何无法撤销的东西。<bookmark mark='b'/>前滚，"
    "是指修好问题再发布一次；一旦数据或客户端已经往前走了，它就是唯一的选择：比如一个已经完成收缩的模式，或者已经用新格式写下的文件。<bookmark mark='c'/>小而频繁的发布让这两者都变得容易，"
    "因为一个10行的变更，回退、评审和二分都很快，这正是第40部分 DORA 研究结论背后的机制。<bookmark mark='d'/>由此得出的规则，又是扩展与收缩那条规则："
    "让每次发布在最后一个不可逆的步骤之前都能回退，并让那一步放在最后。",
"Some failures appear only under real traffic, so large":
    "有些故障只在真实流量下才会出现，所以大型服务就在真实流量下测试，小心翼翼地测试。<bookmark mark='a'/>影子流量把真实请求复制一份发给新版本，把它的答案和旧版本的答案作比较，"
    "而用户看到的始终只有旧版本的答案。<bookmark mark='b'/>暗发布为真实用户运行一个新功能的工作，但把结果藏起来，以便在任何人依赖它之前，先测出它的开销。"
    "<bookmark mark='c'/>而紧急停止开关，是一个不用部署就能在几秒钟内关掉某个功能的开关；它本身也必须经过测试，因为它只会在最糟糕的那一天被用到。"
    "<bookmark mark='d'/>每一种做法，都把一次发布从一个不可逆的时刻，变成一连串经过测量、可以撤销的步骤。",
# ------------------------------------------------------------------ s09_frontier
"Chapter eight. Frontier: merging and building, correctly.":
    "第八章：前沿：正确地合并与构建。",
"Merging by lines is the frontier's first target. <bookmark":
    "按行合并，是前沿的第一个目标。<bookmark mark='a'/>两个分支各自添加了一条导入，一条在列表中间，一条在末尾。基于行的合并可能会报告冲突，尽管它的含义只是一个导入的集合。"
    "<bookmark mark='b'/>更糟的是，它会悄悄接受那些在含义上相互冲突的编辑：一个分支给一个函数改了名，另一个分支添加了一处对它旧名字的调用，合并后的程序就再也运行不了了。"
    "<bookmark mark='c'/>结构化合并会解析每个版本，然后合并语法树；这是 Sven Apel 和同事在2011年提出的，较新的工具，比如 Spork 和 Mergiraf，"
    "也是这样做的。<bookmark mark='d'/>开放问题是更深一层的那个：一种在语义上安全的合并，它的结果实现了两项变更各自的意图，并由测试、类型或证明来检验。",
"Build systems have their own correctness questions.":
    "构建系统有它自己的正确性问题。<bookmark mark='a'/>如果一次增量构建的输出等于一次干净构建的输出，它就是正确的；如果没有运行任何不必要的东西，"
    "它就是最小的。<bookmark mark='b'/>当声明的依赖有错时，这两点都会失败，所以较新的工具，比如 Neil Mitchell 的 Rattle，会追踪一个任务实际读取的每一个文件，"
    "而不是相信它声明了什么。<bookmark mark='c'/>版本求解需要完备的求解器：只要存在解，就能找到它；不存在解时，能证明并解释这一点；同时在真实的软件包全集上，"
    "跑得和贪心猜测一样快。<bookmark mark='d'/>而大规模的可重现性已经近在眼前：Debian 和 NixOS 能逐位一致地重建它们的大部分软件包，"
    "剩下的那几个百分点，是一条由编译器、归档格式和时钟构成的长尾。",
"Open problems. <bookmark mark='a'/> Semantic merge:":
    "开放问题。<bookmark mark='a'/>语义合并：在合并之前就检测出，两项能干净合并的变更会互相破坏。<bookmark mark='b'/>依赖演化："
    "预测哪一次升级会让程序出问题，并自动修复它。<bookmark mark='c'/>有保证的测试选择：选出最少的测试，仍能捕获一项变更的缺陷，即使依赖是在运行时才被发现的。"
    "<bookmark mark='d'/>还有安全发布：在限定坏版本可能造成的预期危害的前提下，找出最快的发布计划。<bookmark mark='e'/>本部分的研究题要求找出最好的合并队列策略，"
    "包括它的批次大小和二分的顺序，前提是每项变更都有它自己学习得到的失败概率。",
"One more frontier is arriving quickly: authors that are":
    "还有一个前沿正在快速到来：身为程序的作者。<bookmark mark='a'/>2016年，Google 代码库里的大部分变更，就已经是由自动化系统做出的：依赖更新、大规模重构和生成的代码，"
    "每天4万项变更中大约有2.4万项。<bookmark mark='b'/>AI 编程智能体带来了新的作者，它们能非常快地写出许多看似合理的补丁。于是合并队列、测试和金丝雀，"
    "就成了每一个补丁的裁判，而第40部分已经展示过，一个测试套件可能漏掉多少东西。<bookmark mark='c'/>来源证明比以往任何时候都重要：一项变更是谁或什么写的，"
    "基于哪些输入，又是谁评审的，都记录在签名的提交和证明文件里。<bookmark mark='d'/>开放问题是：如何让评审和测试变更的速度，随作者的数量增长，而不是随评审者的数量增长。",
# ------------------------------------------------------------------ s10_outro
"What we built in this part. A git object store whose names":
    "我们在这一部分搭建了什么。一个 git 对象存储，它给出的名字和真正的 git 一致，以及这些名字构成的 Merkle 图。合并基础、三方合并和它们的冲突，变基，"
    "以及用对数时间完成的二分查找。增量存储，用三十分之一的空间存下一个文件的40个版本。一个相信哈希而不是时钟、并且能提前停止的构建系统，以及并行构建的工作量与跨度。"
    "把软件包版本看作可满足性问题，并通过一个你能读懂的归约，证明它是 NP 完全的。还有合并队列、测试选择、金丝雀发布和数据迁移，它们一点一点地交付一项变更。三台机器，"
    "一个思想：按内容给事物命名，只重做一项变更能触及的部分。",
"Where this comes back. Part 42's browser caches assets by":
    "这些内容会在哪里再出现。第42部分的浏览器按内容哈希来缓存资源。第43部分给服务之间的接口加上版本，并以兼容的方式推出它们。第44部分把金丝雀变成有正规统计的实验。"
    "第50部分在事故的压力下发布和回滚。第55部分和第61部分会回到供应链，以及一个编译器到底能不能被信任的问题。",
"In practice. Make small commits whose messages say why,":
    "实践中。做小的提交，让提交信息说明为什么；只属于你自己的工作就变基，共享的工作就合并。出问题时，让 git bisect 运行你的测试脚本；慌张之前，先查一查 reflog。"
    "声明你的构建用到的每一个输入，让构建是密封的，并且带缓存。提交锁文件，有意识地更新依赖，依赖宁可少一些、维护得好一些。还有，通过合并队列、金丝雀、功能开关和扩展—收缩式的迁移来交付。",
"Six problems, with full solutions in the part's notes. Pause":
    "6道习题，完整的解答在本部分的笔记里。你可以在任何一道题上暂停。第5道是一道构建题：给我们的构建引擎加一个共享的输出缓存，以输入的哈希为键，并测一测第二台机器需要做的事有多么少。"
    "最后一道标了星号，是一道研究题：当每项变更都带着它自己学习得到的失败概率时，最好的合并队列策略是什么。",
"Next time, Part 42: the browser and the web. How a URL":
    "下一次，第42部分：浏览器与 Web。一个 URL 是怎样变成像素的：经过解析、文档树、布局和绘制；JavaScript 的事件循环，以及单独一帧的时间预算；同源策略，"
    "以及它能阻止的那些攻击；还有让 Web 应用离线也能工作的缓存和 service worker。",
"The books and papers this part follows are on screen and in":
    "本部分所依据的书籍和论文，都列在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
