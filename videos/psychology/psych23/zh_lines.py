"""Chinese narration for psych23: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = '心理学，从零搭建 · 第23部分：语言'

CHAPTERS = {
    'Hook': '无色的绿色想法',
    'Levels': '1. 层级与能产性',
    'Lexicon': '2. 心理词典',
    'Reading': '3. 认出一个词',
    'Sentences': '4. 实时理解句子',
    'Surprisal': '5. 意外之词的代价',
    'Segmentation': '6. 找出词来',
    'Acquisition': '7. 儿童如何学会一门语言',
    'PastTense': '8. 规则还是联想？',
    'Critical': '9. 关键期？',
    'Brain': '10. 大脑中的语言',
    'Thought': '11. 语言与思维',
    'Ledger': '12. 账本',
    'Practice': '13. 实践：言语、阅读、失语症',
    'Frontier': '14. 前沿：语言模型揭示了什么',
    'Outro': '回顾、习题与前路',
}

ZH = {
    # ---------------------------------------------------------------- Hook
    'In 1957 B. F. Skinner, the most famous psychologist in America,':
        "1957年，美国最著名的心理学家 B. F. 斯金纳出版了一本书，把语言解释为由强化塑造的行为，就像鸽子的啄击一样。<bookmark mark='a'/>两年后，一位三十岁的语言学家诺姆·乔姆斯基为它写了一篇书评，三十三页，至今仍有人读。<bookmark mark='b'/>他的核心论点很简单：你听到或说出的几乎每一个句子都是新的。你以前从没遇到过它，所以任何强化的历史都不可能塑造出它。<bookmark mark='c'/>而且儿童学语言很快，学的是他们碰巧听到的任何东西，最后却都掌握了差不多相同的语法。<bookmark mark='d'/>这篇书评帮助开启了认知科学。它引发的争论，即语言有多少是先天的、有多少是从统计中学来的，到现在已经持续了将近七十年，而机器也加入了进来。",
    "Chomsky's most famous example came from his book of 1957.":
        "乔姆斯基最著名的例子出自他1957年的书。<bookmark mark='a'/>Colorless green ideas sleep furiously，无色的绿色想法狂怒地睡觉。<bookmark mark='b'/>现在把它倒过来：furiously sleep ideas green colorless。<bookmark mark='c'/>这两个句子以前都没人说过，而且都毫无意义。<bookmark mark='d'/>可是每一个说英语的人都知道，第一句是英语，第二句不是。<bookmark mark='e'/>所以，懂一门语言不只是知道自己听过哪些词串。它是否不只是统计，是另一个问题，而本部分的结尾，正是只学统计的机器。",
    'Before going on, an experiment on you.':
        "继续之前，先在你身上做个实验。<bookmark mark='a'/>这是一串来自一门你不懂的语言的音节。没有空格，也没有停顿。只要在心里跟着把音节读出来就行。<bookmark mark='b'/>继续读。<bookmark mark='c'/>现在问一个问题：下面这两个，哪一个是这门语言里的词？golabu，还是 labubi？选一个，记在心里。第六章会告诉你选得对不对，以及一个八个月大的婴儿是怎么做到的。",
    'This part asks how a finite experience gives an infinite language.':
        "本部分要问的是：有限的经验，如何产生无限的语言。<bookmark mark='a'/>我们从语言的层级开始，从声音到意义，以及每一层上的能产性。<bookmark mark='b'/>然后是阅读：一个识别词的网络，以及一个意外之词的代价，用成千上万个阅读时间来测量。<bookmark mark='c'/>然后是学习：在语流中找出词，心理学里争论最多的一个网络，以及是否存在关键期。<bookmark mark='d'/>然后是大脑中的语言，以及你的语言是否塑造你的思维方式。<bookmark mark='e'/>最后，只从文本中学习语言的机器，对这一切告诉了我们什么。",
    "This is Part 23 of Psychology, Built, the sixth part of Act Five, on thinking: language.":
        "这是《心理学，从零搭建》第23部分，第五幕“思维”的第六部分：语言。",
    # ---------------------------------------------------------------- Levels
    'Chapter one. Levels and productivity.':
        '第一章。层级与能产性。',
    'What do you know when you know a language?':
        "当你懂一门语言时，你知道的是什么？语言学家把它分成若干层级。<bookmark mark='a'/>声音：一小组对立，比如让 bat 和 pat 成为不同词的 b 和 p。词的组成部分：unhappiness 是 un、happi 和 ness。词：一个成年读者认识好几万个。<bookmark mark='b'/>句子：狗咬了人，不是人咬了狗，尽管用的是同样的词。意义：一个句子关于世界说了什么。还有使用：“你能把盐递过来吗”，并不是在问你的胳膊行不行。<bookmark mark='c'/>在每一层上，单位都按规则组合成多得列举不完的东西。这就是能产性，也就是乔姆斯基的意思。",
    'In 1958 Jean Berko found a way to see productivity in children.':
        "1958年，让·伯科找到了一个在儿童身上看到能产性的办法。<bookmark mark='a'/>她给孩子看一个虚构小生物的图片：这是一只 wug。然后是两只：现在有两只了，有两只什么？<bookmark mark='b'/>孩子们回答 wugs，词尾用得正确，而这个词他们从没听过。动词也一样：一个会 rick 的人，昨天也做了这件事，他 ricked 了。<bookmark mark='c'/>他们是在把规则用到新词上，而不是重复听过的形式。儿童还会造出大人从不说的形式，比如 goed 和 mouses，这一点到第八章会很重要。",
    'f"Words have statistics, and the most famous is Zipf\'s law.':
        "词有统计规律，最著名的是齐普夫定律。<bookmark mark='a'/>这里是三十部小说，大约四百万个词，六万种不同的词。按出现次数给词排名：the、and、to、of、a。<bookmark mark='b'/>在对数坐标上，频率落在一条直线上：频率是名次的幂函数，指数为{d['s']:.2f}。乔治·金斯利·齐普夫在许多语言中发现了这一点，认为它揭示了一条省力原则。<bookmark mark='c'/>但1957年乔治·米勒指出，一只随机敲字母和空格的猴子，也会产生幂律。就是这条，指数{d['m_s']:.2f}，呈阶梯状。<bookmark mark='d'/>所以，这条定律本身对心智说明不了多少。词是什么、人们怎样使用它们，需要的不只是对数图上的一条直线。",
    # ---------------------------------------------------------------- Lexicon
    'Chapter two. The mental lexicon.':
        '第二章。心理词典。',
    'f"Somewhere you store tens of thousands of words,':
        "你在某处储存着几万个词，并在零点几秒内找到其中任何一个。<bookmark mark='a'/>这里是衡量方式之一。自然故事语料库包含十个短故事，一万个词，每次只给读者看一个词，读者按键看下一个。每个词大约有{s['readers_median']:.0f}人读过。<bookmark mark='b'/>常见词读得更快。在长度相同的情况下，一个词的频率每增加十倍，大约节省{-coef['logfreq']:.0f}毫秒。<bookmark mark='c'/>更长的词耗时更多，每个字母几毫秒。<bookmark mark='d'/>在词汇判断任务中，人们要判断一个字母串是不是词，频率效应要大得多。查找一个词是阅读它的很大一部分，而高频词被找到得更快，仿佛词典是按使用次数排序的。",
    'Speech brings a different problem:':
        "言语带来了不同的问题：一个说出的词是随时间到达的，一个音接一个音。<bookmark mark='a'/>威廉·马斯伦-威尔逊在1978年提出，一个词刚开始时，所有与开头相符的词都同时被激活，这就是同类群。每来一个新的音，就淘汰掉不再相符的词。<bookmark mark='b'/>这里用字母代替声音，词典有三万个词。听到 t 之后，候选词有一千多个。听到 t、r、e 之后，剩下五十四个。到第五个字母，只剩下 trespass 和它自己的变化形式。<bookmark mark='c'/>人们常常在一个说出的词结束之前就认出它，大约就在这个唯一性点上。<bookmark mark='d'/>TRACE 模型用相互竞争的单元和层级之间的反馈来做到这一点，与下一章的阅读模型是同一个思路。",
    # ---------------------------------------------------------------- Reading
    'Chapter three. Recognizing a word.':
        '第三章。认出一个词。',
    'Here is a puzzle about reading.':
        "这是一个关于阅读的谜题。<bookmark mark='a'/>1969年杰拉尔德·赖歇尔，以及1970年丹尼尔·惠勒，把一个词，比如 work，或者单独一个字母，比如 K，闪现几分之一秒，随后是一个由井号组成的掩蔽。然后让人们选择最后一个位置上是哪个字母：K 还是 D？<bookmark mark='b'/>巧妙之处在于，两个选项都能组成词，work 和 word，所以懂英语并不能帮你猜。<bookmark mark='c'/>然而，字母在词里时，人们报告得比它单独出现时更准确。<bookmark mark='d'/>看到整体，帮助他们看到了部分。如果你是先读字母再读词，这怎么可能？",
    'In 1981 James McClelland and David Rumelhart answered with a network.':
        "1981年，詹姆斯·麦克莱兰和戴维·鲁梅尔哈特用一个网络作了回答。<bookmark mark='a'/>它有三个层级：字母的特征，比如左边的一道竖线；四个位置上各自的字母；以及词。彼此一致的单元相互兴奋：左边的竖线使 K 兴奋，第四个位置上的 K 使 work 兴奋。不一致的单元相互抑制。<bookmark mark='b'/>在词这一层内部，每个词抑制其他所有词，所以词与词相互竞争。<bookmark mark='c'/>而且词会把激活向下送回它们的字母。这条向下的箭头是关键。<bookmark mark='d'/>每个单元把来自活跃单元的兴奋和抑制加起来，按比例把激活推向最大值或最小值，并向静息水平衰减。我们使用麦克莱兰和鲁梅尔哈特发表的参数，常见词的静息水平比罕见词稍高一点。",
    'f"Now let Psyche read.':
        "现在让普赛克来读。<bookmark mark='a'/>呈现 work 时，它的四个字母激活了 work 这个词。几个周期之内，work 就成了最活跃的词，并开始把激活送回自己的字母，包括 K。<bookmark mark='b'/>所以词里的 K 比单独出现的 K 升得更快、更高，掩蔽到来并开始抹掉字母时，它也更高。<bookmark mark='c'/>按赖歇尔的二选一读出，词条件的准确率最多高出{gain:.0f}个百分点，而像 O W R K 这样的非词完全没有优势。<bookmark mark='d'/>这个效应比人身上的小，但它的原因一目了然：关于词的知识向下流入对字母的看见。知觉并不只是自下而上的，这是第14部分的主题，在语言的每一层都会再次出现。",
    # ---------------------------------------------------------------- Sentences
    'Chapter four. Sentences in real time.':
        '第四章。实时理解句子。',
    'Sentences arrive one word at a time,':
        "句子一次一个词地到来，而你边来边理解，这是有代价的。<bookmark mark='a'/>读一读这句：the horse raced past the barn，马跑过了谷仓。<bookmark mark='b'/>Fell。大多数人会卡住，或者认定这不是英语。<bookmark mark='c'/>但它是。raced 可以是被动，就像 the horse that was raced past the barn fell：被人赶着跑过谷仓的那匹马摔倒了。<bookmark mark='d'/>或者：the old man the boats。the old man 先是一个名词短语，直到 man 原来是动词：老人们驾着船。<bookmark mark='e'/>托马斯·贝弗把这些叫作花园路径句。读者边读边认定一种分析，一旦它被证明是错的，就要付出代价。",
    'How do we know when the cost is paid?':
        "我们怎么知道代价是什么时候付的？<bookmark mark='a'/>看眼睛。眼动仪记录眼睛停在哪里、停多久，以及什么时候往回跳。<bookmark mark='b'/>1982年，林恩·弗雷泽和基思·雷纳发现，在打破最初分析的那个词上，注视变长，眼睛还常常回到前面的词。<bookmark mark='c'/>Since Jay always jogs a mile seems like a short distance：a mile 起初被当作杰伊跑的距离，而 seems 迫使读者建立一个新的结构。<bookmark mark='d'/>这里画出的路径是这种模式的示意，不是记录下来的某个读者。",
    'f"One way to measure surprise is with a language model.':
        "衡量意外的一种方法是用语言模型。<bookmark mark='a'/>普赛克在三十部小说上训练了一个三元语法模型：在前两个词已知时，每个词出现的概率。意外度就是这个概率的负对数，单位是比特。<bookmark mark='b'/>这是那两个关于马的句子，逐词列出。fell 在两句中都是{s0[-1]:.0f}比特，完全一样，因为模型只看得见 the barn。<bookmark mark='c'/>花园路径存在于结构之中，而两个词的上下文装不下结构。<bookmark mark='d'/>约翰·黑尔在2001年证明，用概率语法算出的意外度确实会在 fell 处陡增。更好的模型看得更多。下一章会在成千上万个真实的词上测量意外的代价，在那里，就连三元语法模型也表现得出奇地好。",
    # ---------------------------------------------------------------- Surprisal
    'Chapter five. The cost of a surprising word.':
        '第五章。意外之词的代价。',
    'Surprisal turns this into a theory.':
        "意外度把这一点变成了理论。<bookmark mark='a'/>约翰·黑尔在2001年提出，一个词所需的努力就是它的意外度：在前面所有内容已知时，它的概率的负对数。<bookmark mark='b'/>罗杰·利维在2008年说明了为什么会这样。假设读者对目前为止句子的每一种可能分析都保持一个概率。下一个词到来时，信念必须更新，而更新的大小，用相对熵来衡量，恰好就是这个词的意外度。<bookmark mark='c'/>于是，一个量就涵盖了花园路径、可预测的词以及介于两者之间的一切，而理论认为阅读时间与它成正比增长。<bookmark mark='d'/>最妙的是，它可以在任何文本上、用任何语言模型、对照任何阅读时间来检验。",
    'f"Here is the start of the first story in the Natural Stories corpus:':
        "这是自然故事语料库第一个故事的开头：if you were to journey to the north of England，假如你要去英格兰北部旅行。<bookmark mark='a'/>上方是每个词在普赛克的小说三元语法模型下的意外度。journey 是意外的那个，{surp[jw]:.0f}比特；you 和 the 几乎不费代价。<bookmark mark='b'/>下方是读者在每个词上花的平均时间。逐词来看它很嘈杂：阅读时间取决于长度、频率，以及读者的注意力恰好在哪里。<bookmark mark='c'/>要看清这种关系，我们需要同时看全部一万个词。",
    'f"Here they are.':
        "它们来了。<bookmark mark='a'/>全部一万个词，按意外度分成十组，从最可预测的十分之一到最不可预测的十分之一。平均阅读时间稳步上升，整个范围内大约增加{d['bin_rt'][-1] - d['bin_rt'][0]:.0f}毫秒。<bookmark mark='b'/>但意外的词往往也又长又罕见，而这本身就会让阅读变慢。把所有因素放在一起拟合，在长度和频率固定时，意外的代价出现在意外之词的下一个词上：每比特{coef['prev_surprisal']:.1f}毫秒，非常可靠，而在这个词本身上什么也没有。<bookmark mark='c'/>这在自定步速阅读中很典型，人们还没处理完这个词，就按键看下一个了。眼动研究能更早看到这种代价。<bookmark mark='d'/>纳撒尼尔·史密斯和罗杰·利维发现，在跨越六个数量级的概率范围内，这种关系与意外度呈线性，正如理论所说。三元语法模型很粗糙，却仍然捕捉到了读者期待中某些真实的东西。",
    # ---------------------------------------------------------------- Segmentation
    'Chapter six. Finding the words.':
        '第六章。找出词来。',
    'In the stream at the start of this part, which was a word:':
        "本部分开头的那串音节里，哪一个是词：golabu 还是 labubi？<bookmark mark='a'/>是 golabu。labubi 跨在一个词的结尾和另一个词的开头之间。这串音节由四个虚构的词组成：tupiro、golabu、bidaku 和 padoti，顺序随机，没有停顿。<bookmark mark='b'/>1996年，珍妮·萨弗兰、理查德·阿斯林和埃莉莎·纽波特给二十四个八个月大的婴儿放了两分钟这样的语流。<bookmark mark='c'/>然后他们一次一个地播放词和部分词，测量婴儿朝声音方向看了多久。婴儿听部分词听得更久，也就是那些对他们来说新的序列。<bookmark mark='d'/>两分钟之后，没有意义，没有停顿，他们只凭哪个音节跟在哪个音节后面的统计，就找出了词。",
    "Here's the statistic.":
        "统计量是这样的。<bookmark mark='a'/>从一个音节到下一个音节的转移概率，等于这一对出现的次数，除以第一个音节出现的次数。<bookmark mark='b'/>在词内部，下一个音节是确定的：tu 后面总是 pi。<bookmark mark='c'/>跨过词的边界，下一个音节可能是其他三个词中任何一个的开头，所以概率大约是三分之一。<bookmark mark='d'/>在它下降的地方切开，语流就散成了一个个词。部分词跨着一个低谷，得分比词低。普赛克不需要别的东西。",
    'How much exposure does it take?':
        "需要多少接触？<bookmark mark='a'/>普赛克的切分器在语流中出现几十个词之后，就能可靠地找出这些词。婴儿听了大约一百八十个。<bookmark mark='b'/>后来的研究在音调和图形上、在其他动物身上也发现了同样的学习：这是一个通用的统计学习者，不只是语言学习者。<bookmark mark='c'/>婴儿的证据有多强？2017年，布莱克和伯格曼在一项元分析中汇总了这些研究。他们发现，在对原始研究的近似重复中，有一个小而可靠的效应；而在所有使用转移概率的设计中，没有可靠的效应。<bookmark mark='d'/>而且真实的言语里有各种长度的词，由许多不同的声音说出，所以概率的下降只是词边界的线索，而不是配方。",
    # ---------------------------------------------------------------- Acquisition
    'Chapter seven. How children learn a language.':
        '第七章。儿童如何学会一门语言。',
    'Children do all of this in about two years.':
        "儿童大约用两年就做到了这一切。<bookmark mark='a'/>大约六个月开始咿呀学语，一岁左右说出第一个词，第二年词汇量猛增，出现双词组合，然后是语法：词尾、疑问句、从句套从句。这些是典型的范围，个体儿童的差异很大。<bookmark mark='b'/>每一个正常发育的儿童，在每一种语言中，都按这个顺序经过这些节点。<bookmark mark='c'/>而且没有人教两岁孩子语法。对语法的纠正很少见，孩子们也大多不理会。",
    "Chomsky's strongest argument is about learning.":
        "乔姆斯基最有力的论证是关于学习的。<bookmark mark='a'/>儿童听到的每一个句子都与目标语言相符，也与包含它的每一种更大的语言相符。如果没有人告诉他们哪些句子不允许，是什么阻止孩子认定一门过大的语言？<bookmark mark='b'/>1967年，马克·戈尔德证明，在许多这样的语言族中，只得到例子的学习者无法保证识别出正确的语言。<bookmark mark='c'/>乔姆斯基的结论是，儿童一定自带约束，即普遍语法，它预先排除了大多数可能的语言。<bookmark mark='d'/>统计的回答是：一个预期合乎语法的句子会出现的学习者，会注意到哪些句子从未出现。如果一种结构到现在本该出现一百次却没有出现，这就是证据。概率把沉默变成了一种负面证据，有了它，学习问题就容易得多。争论还在继续，而本部分的前沿，就是只从文本中学习的机器。",
    'Words are learned both fast and slowly.':
        "词的学习既快又慢。<bookmark mark='a'/>1978年，苏珊·凯里和埃尔莎·巴特利特顺口对学龄前儿童说了一次：把那个铬色的托盘拿给我，不是红的那个。一周后，许多孩子仍然知道这个新颜色词的一些东西。一次接触开启一个词，还需要多得多的接触才能完成它。<bookmark mark='b'/>推断会有帮助：第22部分的大小原则，以及一个新词指的是某种还没有名字的东西这一假设。<bookmark mark='c'/>输入也很重要。贝蒂·哈特和托德·里斯利在1995年记录了四十二个家庭，估计儿童到三岁时听到的词有很大差距，常被引用为三千万。后来的研究对这个差距的大小有分歧，它取决于什么算作对孩子说的话。孩子听到的谈话的数量和种类很重要，这一点没有争议；重要到什么程度，又该怎样改变政策，是第54部分的问题。",
    # ---------------------------------------------------------------- PastTense
    'Chapter eight. Rules or associations?':
        '第八章。规则还是联想？',
    "Children's errors are the best evidence about what they learn.":
        "儿童的错误是关于他们学到了什么的最好证据。<bookmark mark='a'/>年幼的孩子常常正确地说出 went。然后有一段时间，他们也会说 goed。后来 went 又回来了。这就是著名的 U 形曲线。<bookmark mark='b'/>说 goed 的阶段看起来像是在学一条规则，加 ed，并用得太广。<bookmark mark='c'/>这个低谷有多深？加里·马库斯和同事在1992年统计了二十五个儿童的录音语料。过度规则化平均只占他们所用不规则过去式的百分之4.2。<bookmark mark='d'/>所以低谷是真的，但很浅：多年里以很低的比率出错，而不是崩溃。这里画出的曲线是这种模式的示意。",
    'f"In 1986 David Rumelhart and James McClelland built a network':
        "1986年，戴维·鲁梅尔哈特和詹姆斯·麦克莱兰搭建了一个学习过去时的网络，里面任何地方都没有规则。普赛克的版本更小。<bookmark mark='a'/>每个动词同时以两种方式输入：一个代表这个动词本身的单元，以及代表它末尾几个字母的单元，这些单元与所有以同样字母结尾的动词共享。输出选择加 ed，或者某个不规则形式。<bookmark mark='b'/>首先它学十个常见动词，大多是不规则的，比如 go、be 和 have，并把它们背下来。<bookmark mark='c'/>然后词汇量涌入{d['n_regular']}个规则动词。加 ed 这个答案通过共享的词尾开始占上风，有一段时间不规则动词出错：网络说出了 goed。<bookmark mark='d'/>继续训练，每个动词自己的单元又把它的形式赢了回来。一条 U 形曲线，来自一个单一的机制，里面没有规则。",
    'The network started the most argued-over debate in cognitive science.':
        "这个网络引发了认知科学中争论最多的一场辩论。<bookmark mark='a'/>1988年，史蒂芬·平克和艾伦·普林斯指出，原始网络的 U 形来自突然改变训练集，就像普赛克的版本一样，而儿童的词汇增长要平缓得多。它在处理新动词，以及发音相同但过去式不同的词时也有困难。他们的替代方案是：不规则形式作为词储存，规则形式来自一条规则。<bookmark mark='b'/>网络一方作了回应。后来的模型不需要突然的变化就能学会，并像人一样推广到新动词；而且不规则动词成族出现，比如 sing、sang 和 ring、rang，网络能自然地捕捉到这一点。争论转向了大脑和其他语言，至今没有定论。<bookmark mark='c'/>双方都同意的是：儿童的过去时是推广，不是模仿。没有哪个大人会说 goed。",
    # ---------------------------------------------------------------- Critical
    'Chapter nine. A critical period?':
        '第九章。关键期？',
    "Is there an age after which a language can't be fully learned?":
        "是否存在一个年龄，过了它，一门语言就无法完全学会？证据都不太让人放心。<bookmark mark='a'/>吉妮在1970年被发现，当时十三岁，此前的童年遭受了极端的隔离和虐待。她学会了很多词，却始终没有掌握母语者的语法。但她只是一个孩子，而且是一个严重被剥夺的孩子，所以语言无法与她所经历的其他一切分开。<bookmark mark='b'/>一个更干净的情形是：听力正常的父母所生的聋童，有时到上学或更晚才接触到手语。雷切尔·梅伯里和同事发现，早年没有接触过任何语言的聋人成年后学英语，学得不如从婴儿期就打手语的聋人，也不如早年听过另一种语言的人。早年接触某种语言，任何一种语言，似乎最为重要。",
    'For second languages, the question is about the age of starting.':
        "对于第二语言，问题在于开始的年龄。<bookmark mark='a'/>1989年，杰奎琳·约翰逊和埃莉莎·纽波特测试了四十六名以汉语或韩语为母语的人，他们在三岁到三十九岁之间移居美国。到达得越晚，他们的英语语法得分就越低。<bookmark mark='b'/>但到达年龄与教育、动机、使用年数和身份认同交织在一起，所以相关无法定论。<bookmark mark='c'/>2018年，约书亚·哈茨霍恩、约书亚·特南鲍姆和史蒂芬·平克让六十七万人参加了一个在线语法测验，并拟合了一个能把当前年龄、开始年龄和经验年数分开的模型。<bookmark mark='d'/>他们估计，学习语法的能力一直保持在接近顶峰的水平，直到大约十七岁半，然后下降：这是一个关键期，但比人们以为的晚得多，而它的原因是生物的还是社会的，尚不清楚。开始得晚的人，在能力下降之前用来学习的时间更少，所以人们最终掌握的语法，从早得多的开始年龄起就在下降。这里画出的曲线是这些形状的示意，不是他们的数据。",
    # ---------------------------------------------------------------- Brain
    'Chapter ten. Language in the brain.':
        '第十章。大脑中的语言。',
    'Language was the first mental faculty tied to a place in the brain.':
        "语言是第一种与大脑中某个位置联系起来的心理能力。<bookmark mark='a'/>1861年，保罗·布洛卡检查了一位只能说出一个音节 tan 的病人。病人死后，布洛卡发现他左侧额叶后部受损。像他这样的病人说话断断续续，但能听懂大部分内容。<bookmark mark='b'/>1874年，卡尔·韦尼克描述了损伤位置更靠后的病人，他们说话流利，却说不出什么意思，理解也很差。<bookmark mark='c'/>两个区域由一束纤维相连，构成了经典模型：产出在前，理解在后。<bookmark mark='d'/>现代的损伤研究模糊了这条界线。两个区域都参与两者，也参与其他事情，正如第7部分对任何一区一功能的图谱所提出的警告。",
    'Today the picture is a network.':
        "今天的图景是一个网络。<bookmark mark='a'/>叶夫根尼娅·费多连科和同事通过对比句子和非词列表，找出每个人自己的语言区域，然后在其他所有任务上检验这些区域。<bookmark mark='b'/>这些区域对语言有反应，无论是书面的还是口语的，无论是这个人懂的哪一种语言。<bookmark mark='c'/>而它们对算术、音乐、工作记忆以及大多数推理几乎没有反应。<bookmark mark='d'/>这与病人的情况相符：严重失语、听不懂一个句子的人，仍然能做算术、下国际象棋、欣赏音乐。在大脑中，语言和思维是可以分开的。<bookmark mark='e'/>方法是第8部分的：先在每个人身上定位，再检验，永远不要仅凭位置推断功能。",
    'And when? EEG, from Part 8, has the timing.':
        "那么什么时候？第8部分的脑电图能给出时间。<bookmark mark='a'/>1980年，玛尔塔·库塔斯和史蒂文·希利亚德让人们阅读这样的句子：he spread the warm bread with socks，他用袜子在温面包上抹东西。在意外的词出现大约四百毫秒后，大脑产生了一个负波，即 N400。<bookmark mark='b'/>它的大小跟踪这个词的可预测性：一种接近意外度的大脑测量。<bookmark mark='c'/>1992年，李·奥斯特豪特和菲利普·霍尔科姆发现，语法违规会带来一个更晚的正波，即 P600。<bookmark mark='d'/>意义和结构在时间上留下了不同的印记，不过二者分得有多清楚，仍有争论。这里画出的波形是示意。",
    # ---------------------------------------------------------------- Thought
    'Chapter eleven. Language and thought.':
        '第十一章。语言与思维。',
    'Does the language you speak shape how you think?':
        "你说的语言会塑造你的思维方式吗？<bookmark mark='a'/>本杰明·李·沃尔夫是一位消防检查员和业余语言学家，他在二十世纪三四十年代主张，说不同语言的人会被各自的语法引向不同的世界观。<bookmark mark='b'/>强的版本，即语言决定思维，没有相应的词某些想法就无法想到，如今几乎没有人捍卫；第十章的病人没有语言也在思考。<bookmark mark='c'/>弱的版本，即语言会轻推知觉、记忆和注意，是可以检验的。<bookmark mark='d'/>而且变化是有限度的。布伦特·柏林和保罗·凯在1969年发现，各种语言的基本颜色词数量不同，但增加的顺序大体是有规律的。是约束，不是混乱。",
    "Here's a well-known test of the weak version.":
        "这是对弱版本的一个著名检验。<bookmark mark='a'/>俄语有两个表示蓝色的基本词：goluboy 指较浅的蓝，siniy 指较深的蓝。<bookmark mark='b'/>2007年，乔纳森·威纳沃和同事发现，两种蓝色分别落在这条边界两侧时，说俄语的人分辨它们比落在同一侧时更快。说英语的人看同样的蓝色，没有这种优势。<bookmark mark='c'/>而当说俄语的人必须同时默念一串数字，也就是承受言语负荷时，这种优势消失了；而记住一个空间图案时则不会。语言似乎在实时起作用。<bookmark mark='d'/>后来有几项研究没有发现这类类别效应，或者发现它取决于颜色是怎样挑选的。账本把这个主张记为有争议。",
    'Numbers give a sharper case.':
        "数字提供了一个更鲜明的例子。<bookmark mark='a'/>生活在亚马孙一条河边的皮拉罕人，没有表示精确数目的词，只有表示较少和较多的词。<bookmark mark='b'/>2008年，迈克尔·弗兰克和同事让皮拉罕人用自己的一排物体去对应另一排物体。两排都在眼前时，他们做得很好。<bookmark mark='c'/>但当这组物体必须靠记忆，或者要与一组被藏起来的物体对应时，他们的错误随物体数目增加而增加。<bookmark mark='d'/>数词看起来像是一种认知技术：一种把精确数量保持在心里的工具，而不是数量这个概念本身的来源。这是沃尔夫的弱版本，而在这里它成立。",
    # ---------------------------------------------------------------- Ledger
    'Chapter twelve. The Ledger.':
        '第十二章。账本。',
    'Six rows today.':
        "今天有六行。第一行：在短暂呈现的词里，一个字母比单独出现时被报告得更准确。<bookmark mark='a'/>原始研究：赖歇尔，1969年。<bookmark mark='b'/>记录：第二年惠勒的重复，以及此后的许多研究，包括用可发音的非词所做的研究。<bookmark mark='c'/>一个稳健的效应，也是交互模型的奠基数据。<bookmark mark='d'/>已重复。",
    'The second: infants can find word boundaries':
        "第二行：婴儿能根据音节之间的转移概率找出词的边界。<bookmark mark='a'/>原始研究：萨弗兰、阿斯林和纽波特，1996年。<bookmark mark='b'/>记录：2017年布莱克和伯格曼对婴儿研究的元分析。<bookmark mark='c'/>在近似重复中小而可靠，在所有使用转移概率的设计中则不可靠。<bookmark mark='d'/>已重复，效应较小。",
    "The third: reading time grows with a word's surprisal.":
        "第三行：阅读时间随一个词的意外度增长。<bookmark mark='a'/>原始研究：史密斯和利维，2013年，使用眼动和自定步速阅读。<bookmark mark='b'/>记录：此后的许多语料库和语言模型，以及本部分在自然故事语料库上的拟合，代价落在下一个词上。<bookmark mark='c'/>这是心理语言学中最稳定的关系之一，不过哪个语言模型拟合得最好，仍是一个悬而未决的问题。<bookmark mark='d'/>已重复。",
    'The fourth: there is a sharp age':
        "第四行：存在一个明确的年龄，过了它，第二语言的语法就无法完全学会。<bookmark mark='a'/>原始研究：约翰逊和纽波特，1989年。<bookmark mark='b'/>记录：一些研究发现的是逐渐下降而不是截断，以及哈茨霍恩和同事的六十七万人，发现在大约十七岁之后下降。<bookmark mark='c'/>能力随开始年龄下降，这一点有充分支持；是否存在一个明确的关键期，以及原因何在，则没有定论。<bookmark mark='d'/>有争议。",
    "The fifth: a language's colour words":
        "第五行：一种语言的颜色词会加快对跨越其边界的颜色的分辨。<bookmark mark='a'/>原始研究：威纳沃和同事的俄语蓝色研究，2007年。<bookmark mark='b'/>记录：几项没有发现这种类别效应的研究，以及2020年一项结果不一的俄语使用者研究。<bookmark mark='c'/>效应在某些条件和刺激下出现，在另一些条件下不出现。<bookmark mark='d'/>有争议。",
    'And the sixth: speaking two languages improves executive control.':
        "第六行：说两种语言能改善执行控制。<bookmark mark='a'/>原始研究：比亚韦斯托克和同事，2004年。<bookmark mark='b'/>记录：2013年帕普和格林伯格未能找到这种优势，以及2018年莱赫托宁和同事对一百五十二项研究的元分析。<bookmark mark='c'/>校正发表偏倚之前有一个很小的优势，校正之后没有。<bookmark mark='d'/>未能重复。",
    'The tally.':
        "总账。<bookmark mark='a'/>测量站住了：词优效应，以及意外度与阅读时间的关系。<bookmark mark='b'/>那些认为语言会重塑心智其他能力的主张，在颜色和执行控制上，都没有像最初报告的那样站住。<bookmark mark='c'/>这又是第4部分的模式：小样本、灵活的测量，以及人们希望是真的故事。",
    # ---------------------------------------------------------------- Practice
    'Chapter thirteen. In practice: speech, reading and aphasia.':
        '第十三章。实践：言语、阅读和失语症。',
    'The most widely used piece of reading research is a formula.':
        "阅读研究中被使用得最广的成果是一个公式。<bookmark mark='a'/>1948年，鲁道夫·弗莱施提出，更长的句子和更长的词让文本更难读，并给两者加了权重。它的各种版本至今仍内置在文字处理软件里，一些关于通俗语言的法律也要求使用它们。<bookmark mark='b'/>这是它在两个自然故事和《马耳他之鹰》一章上的结果。这些故事是特意写得充满罕见和困难结构的，而它们的得分和哈米特一样容易。<bookmark mark='c'/>这个公式只看得见长度：看不见结构，看不见意外度，也看不见读者已经知道什么。<bookmark mark='d'/>更好的办法是直接测量读者，这是第52部分；或者使用语言模型的意外度，它至少看得见词。",
    'Three more places where this work is used.':
        "这项工作还用在另外三个地方。<bookmark mark='a'/>阅读教学。2000年，美国国家阅读小组回顾了相关实验，发现系统的自然拼读法，也就是教字母如何对应声音，有助于儿童学会阅读，尤其是在早期。关于怎样教阅读的长期争论，是第54部分的内容。<bookmark mark='b'/>失语症。2017年，卡特琳娜·布赖滕施泰因和同事在中风后长期失语的患者中进行了一项大型试验。与等待相比，三周的强化治疗改善了日常交流。强度很重要，而不只是治疗的种类。<bookmark mark='c'/>还有语音识别。用数千小时语音训练的系统，如今在一些基准上已能比肩专业转录员，不过口音、噪声和儿童的声音仍然更难。<bookmark mark='d'/>对于第二语言，最好的建议是第21部分的间隔和测试，再加上大量的输入。",
    # ---------------------------------------------------------------- Frontier
    'Chapter fourteen. Frontier: what language models show.':
        '第十四章。前沿：语言模型揭示了什么。',
    'Machines that learn language from text alone have joined the old argument.':
        "只从文本中学习语言的机器，加入了这场古老的争论。<bookmark mark='a'/>大型语言模型判断只在一个语法点上不同的句子对，比如 the keys to the cabinet are 和 is，大多与人的判断一致。<bookmark mark='b'/>所以大量的语法可以只从字符串中学到，这对“输入太贫乏”的最强主张是一个打击。<bookmark mark='c'/>但看看代价。GPT-3 训练用了大约三千亿个词元的文本，比一个孩子到十岁听到的词多几千倍，而且没有一个与世界相连。<bookmark mark='d'/>所以研究者现在按儿童的预算来训练模型。BabyLM 挑战把训练文本限制在一亿个词或更少，以探问儿童规模的输入能做到什么。",
    'A different approach starts from the child.':
        "另一种方法从儿童出发。<bookmark mark='a'/>2024年，Wai Keen Vong 和同事用大约六十一小时的视频训练了一个网络，这些视频来自一个孩子在六到二十五个月大期间戴在头上的摄像头，还配有这个孩子听到的话语。<bookmark mark='b'/>它学会了把许多日常词语与它们所指的东西联系起来，比如球、汽车和沙子，并能认出这些东西的新图片。<bookmark mark='c'/>这只是一个孩子生活的一小片，里面没有内置任何语法，而它表明，至少词义可以从孩子看到和听到的东西中学到。<bookmark mark='d'/>这类模型还不能说明的，是孩子如何从这么少的输入中得到一套语法。",
    'And one more turn.':
        "还有一个转折。<bookmark mark='a'/>多年来，来自更好语言模型的意外度，对阅读时间的预测也更好。<bookmark mark='b'/>但在2023年，Byung-Doh Oh 和威廉·舒勒发现，超过某个点之后，更大的 Transformer 模型的意外度与人类阅读时间拟合得反而更差。<bookmark mark='c'/>大模型对罕见的名字和事实的预测远比读者好，于是它们的意外和我们的意外分道扬镳。<bookmark mark='d'/>读者的最佳模型并不是文本的最佳模型。读者的期待是有限的，而这种限度的形状，正是心理学。<bookmark mark='e'/>我们粗糙的三元语法模型已经找到了意外的代价。一个按读者塑造的模型还能多带来多少，是一个开放的问题。",
    # ---------------------------------------------------------------- Outro
    'Part twenty-three in ten lines.':
        "用十行话概括第二十三部分。<bookmark mark='a'/>懂一门语言在每一层上都是能产的，从 wug 到从没听过的句子。词遵循齐普夫定律，一只敲打字机的猴子也一样，这是一个警告。常见词被找到得更快，一个说出的词随着到来逐步缩小它的同类群。关于词的知识反馈到对字母的看见之中。读者边读边认定一种分析，花园路径让他们付出代价。阅读时间随意外度增长，在十个故事中如此，在许多语料库中也如此。婴儿和普赛克都靠转移概率在语流中找出词。一个单一的网络给出 U 形的过去时，而心智是否使用规则仍有争论。学一门语言随着开始年龄变难，一直延续到十几岁的后期。语言在大脑中有自己的网络，而那些说它重塑其他能力的主张大多失败了。",
    "Kant's wager.":
        "康德的赌注。<bookmark mark='a'/>第一个反对意见，说数学不能应用于心智，遇到了拟合到一万个词阅读时间上的意外度，以及会阅读和会学习的网络。<bookmark mark='b'/>第二个，说心智不能拿来做实验，遇到了两分钟的虚构语言，婴儿从中学会了词。<bookmark mark='c'/>第三个，说向内观察会扰动你所观察的东西，遇到了在句子展开过程中测得的阅读时间、眼动和脑波，从来不用问读者他们认为自己在做什么。",
    'Where this comes back.':
        "这些内容会在哪里再出现。<bookmark mark='a'/>推理，以及再次出现的规则，是下一部分。语言最早如何开始是第30部分。比较阅读模型是第48部分，大脑对语言反应的编码模型是第49部分。可读的界面是第52部分，阅读教学是第54部分，语言模型知道什么是第60部分。",
    "Seven problems, with full solutions in this part's README.":
        "七道习题，完整解答在本部分的 README 中。<bookmark mark='a'/>一道推导利维的结论：意外度是信念的变化。一道算出语流的转移概率。一道求出一段文本中最常见的词覆盖了多少。一道求出阅读网络中一个单元的稳态。一道勾勒戈尔德的论证。一道在开放数据上扩展阅读时间回归。最后一道带星号，请你设计一个使用虚构动词的研究，让关于过去时的两种解释必须作出不同的预测。想试试的话，可以在这里暂停。",
    'The books and papers behind this part are listed here and in the README.':
        "本部分所依据的书籍和论文列在这里和 README 中。史蒂芬·平克的《语言本能》论证了先天语法，莫滕·克里斯蒂安森和尼克·查特的《语言游戏》则提出了反对的论证。两本都读一读。",
    'Today the mind learned words and grammar from what it heard.':
        "今天，心智从它听到的东西中学会了词和语法。<bookmark mark='a'/>下一次，它要用它们来推理。<bookmark mark='b'/>四张卡片，一条规则，大多数人翻错了卡片。我们是不合逻辑，还是逻辑本就不是衡量心智的合适标尺？这是第24部分：推理与问题解决。",
}

PHRASES = {}
