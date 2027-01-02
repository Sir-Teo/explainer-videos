"""Chinese narration for cs37: see tools/zh_lines.py (literal lines by prefix, computed lines as templates)."""

TITLE = "计算机科学，从零搭建 · 第37部分：网络（二）：可靠的对话"

CHAPTERS = {
    "Hook": "来自法兰克福的三十部小说",
    "Transport": "1. 传输问题",
    "Rdt": "2. 从零开始的可靠性",
    "Windows": "3. 滑动窗口",
    "Tcp": "4. TCP",
    "Rtt": "5. 会学习的定时器",
    "Collapse": "6. 拥塞崩溃",
    "Aimd": "7. AIMD",
    "Mathis": "8. Mathis 公式",
    "Buffers": "9. 队列",
    "Modern": "10. 现代拥塞控制",
    "Num": "11. 作为优化的 TCP",
    "Dns": "12. 名字",
    "Web": "13. 网页的传输",
    "Cdn": "14. 边缘的缓存",
    "OurTcp": "15. 经由我们的 TCP 取来的小说",
    "Frontier": "16. 前沿：拥塞控制能公平吗？",
    "Outro": "回顾、习题，以及它们会在哪里再出现",
}

ZH = {
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "The cure is to manage the queue, and not just size it. Here Reno and CUBIC flows share a ten-megabit link with a thousand-packet buffer.":
        "治疗方法是管理队列，而不只是定下它的大小。这里，一个 Reno 流和一个 CUBIC 流共享一条每秒十兆比特的链路，缓冲区有一千个分组。<bookmark mark='a'/>如果路由器只是丢弃放不下的分组，两个流就会一直把缓冲区填满，时时刻刻都有超过一秒的延迟。<bookmark mark='b'/>随机早期检测，也就是 RED，由 Sally Floyd 和 Van Jacobson 在1993年提出。它在队列满之前就随机丢弃分组，平均队长越长丢得越多，于是流会提早退让。延迟降到四分之一秒。但它的调节旋钮取决于链路，所以很少被打开。<bookmark mark='c'/>CoDel 由 Kathleen Nichols 和 Van Jacobson 在2012年提出，一个旋钮也没有。它测量每个分组等了多久。如果连最短的等待时间也在一百毫秒里一直高于五毫秒，它就开始丢包，越丢越快，直到队列排空。平均延迟是三毫秒，原来是一千毫秒。这里的代价是吞吐量，链路百分之八十八的时间在忙，因为两个往返很长的流重新填满得很慢。流多起来，这个损失就消失了。CoDel 和它的后代 fq_codel，如今运行在 Linux 和许多家用路由器里。",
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
    "Two careful drivers want to join a busy road. Each pulls out when it looks quiet enough.":
        "两位司机想汇入一条繁忙的路。两个人都很小心，等看上去够空了才开出去。<bookmark mark='a'/>其中一位的挡风玻璃上有雨水，每一道水痕都像一辆车。于是这位等啊，等啊。<bookmark mark='b'/>他们遵守的是同一条规则。<bookmark mark='c'/>可一个马上就开走了，另一个几乎没动。有没有哪条规则，能公平对待他们俩？",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "A doctor sees six patients an hour. With one chair in the waiting room, the doctor sometimes sits idle.":
        "一位医生每小时看六个病人。候诊室只有一把椅子，医生有时就闲着。<bookmark mark='a'/>放十把椅子，总会有人等着。<bookmark mark='b'/>那就放三百把。医生还是一小时看六个。可当屋子坐满，最后一位要等五十个小时。<bookmark mark='c'/>椅子很便宜。麻烦恰恰就出在这里。",
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    # ------------------------------------------------------------------ the opening
    "In practice, on long, fast paths, make sure socket buffers can hold a bandwidth-delay product, and try BBR, which on Linux is one setting. At home, turn on fq_codel or CAKE, with the limit just below your link's rate, and bufferbloat disappears. Reuse connections, since every new one costs round trips and a slow start. To see what TCP is doing, use ss with the t and i flags, and Wireshark to draw its sequence numbers over time. And choose DNS times to live on purpose.":
        "在实践中，在又长又快的路径上，确保套接字缓冲区能容纳一个带宽时延积，并试试 BBR，在 Linux 上它只是一项设置。在家里，打开 fq_codel 或 CAKE，把限速设在略低于链路速率的地方，缓冲膨胀就会消失。复用连接，因为每个新连接都要花掉若干个往返和一次慢启动。要看 TCP 在做什么，用带 t 和 i 选项的 ss，再用 Wireshark 画出它的序号随时间的变化。还有，要有意识地选择 DNS 的生存时间。",
    # ------------------------------------------------------------------ the opening
    "Part 38 asks machines to agree over a network that loses and delays messages, where a timeout can never tell a dead machine from a slow one. Part 39 copies data across these round trips, and runs the Job on many machines. Part 42 builds a browser on top of QUIC and TLS. Part 45 rents load balancers and content networks by the hour. And Parts 49 and 50 find retries, backoff and CoDel's ideas inside every large service.":
        "第38部分要求机器在一个会丢失和延迟消息的网络上达成一致，在那里，超时永远无法分辨一台死掉的机器和一台慢的机器。第39部分跨越这些往返来复制数据，并在许多台机器上运行作业。第42部分在 QUIC 和 TLS 之上构建浏览器。第45部分按小时租用负载均衡器和内容分发网络。而第49和第50部分，会在每一个大型服务的内部，找到重试、退避和 CoDel 的思想。",
    # ------------------------------------------------------------------ the opening
    "Half a century after the alternating bit, congestion control still has open questions, and in 2022 it got an impossibility theorem.":
        "在交替位协议之后半个世纪，拥塞控制仍有悬而未决的问题，而在2022年，它得到了一个不可能性定理。<bookmark mark='a'/>为了让队列保持短小，现代算法对时延作出反应，而不等待丢包。稳定下来之后，每一种算法都把排队时延保持在某个小范围之内。<bookmark mark='b'/>但有些时延与拥塞毫无关系。它就是挡风玻璃上的雨水。Wi-Fi 和移动网络成批地交付 ACK。调度器会把分组扣住。<bookmark mark='c'/>Venkat Arun、Mohammad Alizadeh 和 Hari Balakrishnan 证明了：如果这样的时延可以超过一个算法稳定下来的范围，那么就存在一个网络，在其中两条流之一只能得到任意小的份额。<bookmark mark='d'/>原因说起来很简单。一条流无法把自己造成的排队，和它看不到成因的时延区分开来。给它的路径加上一点噪声，它就会以为链路比实际更忙，于是退让。<bookmark mark='e'/>低时延、链路的充分利用，以及抖动之下的公平：三者只能选两个。",
    # ------------------------------------------------------------------ the opening
    "Why not fix TCP? Because it lives in every operating system's kernel, and firewalls all over the Internet read its header, rewrite it, and break anything new. TCP had set hard. So Jim Roskind and a team at Google built a new transport on top of UDP, which those boxes let through. Standardized in 2021 as QUIC, it now carries a large share of the web.":
        "为什么不修好 TCP？因为它活在每一个操作系统的内核里，而遍布互联网的防火墙会读取它的头部，改写它，并弄坏任何新东西。TCP 已经僵化了。于是 Jim Roskind 和 Google 的一个团队在 UDP 之上构建了一个新的传输协议，因为那些盒子会放行 UDP。它在2021年标准化为 QUIC，如今承载着网页流量的很大一部分。<bookmark mark='a'/>它把传输层和 TLS，也就是第30部分的加密，合二为一。一个新连接在发出请求之前只需要一个往返，而原来要两三个。已经认识服务器的客户端，可以在第一个分组里就发出请求。<bookmark mark='b'/>里面是一条条流，每条都有自己的顺序。丢失恢复与拥塞控制和 TCP 很像，但每个分组都会得到一个新的编号，重传的也不例外。所以 Karn 的歧义消失了。<bookmark mark='c'/>几乎所有内容都是加密的，连头部的大部分也是，所以没有任何中间盒能开始依赖它。<bookmark mark='d'/>一个连接有它自己的标识符，所以一部手机走出 Wi-Fi 的范围，在移动网络上仍能保住它的连接。<bookmark mark='e'/>而且它运行在普通程序里，所以它能和浏览器一样快地演进。",
    # ------------------------------------------------------------------ the opening
    "Now the stranger in the white coat. In 2008 Dan Kaminsky found a way to plant a false answer in almost any resolver's cache.":
        "现在来看那个穿白大褂的陌生人。2008年， Dan Kaminsky 找到了一种方法，能在几乎任何解析器的缓存里种下假答案。<bookmark mark='a'/>攻击者向你的解析器询问一个它不可能存过的名字：bank 点 com 下面的一个随机名字。<bookmark mark='b'/>在解析器等待真正答案的时候，攻击者发来伪造的答案。每一个都声称，整个 bank 点 com 的服务器就在攻击者的地址上。<bookmark mark='c'/>一个回复只要带着查询的十六位标识符，就会被接受。如果真正的答案赢了这场赛跑，攻击者就换一个随机名字再问，再赛一次。<bookmark mark='d'/>每场赛跑伪造一百个答案，平均要赛六百五十六次：大约一分钟。然后，使用那个解析器的每个人，访问这家银行的一切，都会被送到攻击者那里。<bookmark mark='e'/>各厂商秘密准备了紧急修复，并于2008年7月一起发布。它为每个查询随机选一个源端口，又多出十六位要猜：要五十天，而原来只要一分钟。真正的修复是 DNSSEC，它用第30部分的公钥给答案签名，从根开始一路向下。",
    # ------------------------------------------------------------------ the opening
    "And here's the surprise. Real TCPs are this algorithm in disguise.":
        "惊人之处就在这里。真实的 TCP 就是这个算法，只是换了一身装扮。<bookmark mark='a'/>链路的价格是流能观察到的东西。对 Reno 和 CUBIC 来说，是分组被丢弃的概率。对 Vegas 这样基于时延的算法来说，是分组在队列里花的时间。<bookmark mark='b'/>每个流根据它路径上的总价格，调整自己的速率。<bookmark mark='c'/>结果发现，每个算法都在最大化一个自己的效用。Steven Low、Srinivas Kunniyur 和 Rayadurgam Srikant 推导出了 Reno 的。它大约是负二分之三，除以往返时间的平方与速率的乘积。令它的导数等于丢失率，就重新得到了 Mathis 公式。所以对长往返时间的不公平，就内置在 Reno 所最大化的东西里。<bookmark mark='d'/>Vegas 让自己固定数量的分组排在队列里，恰好是比例公平的。<bookmark mark='e'/>没有人是这样设计 TCP 的。工程在先，十年之后，理论才解释了它造出的东西。",
    # ------------------------------------------------------------------ the opening
    "BBR listens. Neal Cardwell, Yuchung Cheng, Van Jacobson and their colleagues at Google published it in 2016, and it aims for Kleinrock's point. It doesn't react to losses. It builds a model of the path.":
        "BBR 会听。Neal Cardwell、Yuchung Cheng、 Van Jacobson 和他们在 Google 的同事们在2016年发表了它，瞄准的是Kleinrock 那个点。它不对丢失做出反应。它为路径建立一个模型。<bookmark mark='a'/>瓶颈的带宽，是最近十个往返里 ACK 返回的最高速率。<bookmark mark='b'/>传播时延，是最近十秒里最短的往返时间。<bookmark mark='c'/>然后 BBR 以这个带宽发送，保持大约一个带宽时延积在途。每八个往返，它用一轮稍微发快一点，看看管道是否变大了，再稍微发慢一点，排掉多出来的那部分。<bookmark mark='d'/>它启动时不断翻倍，然后排空自己造成的队列。每隔十秒，它会短暂地清空管道，重新测量时延。这是我们的 BBR 在跨大西洋路径上的窗口。你能看到启动时的尖峰，然后是稳定在两个管道的上限，实际在途的大约是一个管道，每次重新测量时有一个凹陷。<bookmark mark='e'/>至于丢失，单凭它本身，根本不被当作拥塞。",
    # ------------------------------------------------------------------ the opening
    "The cure is to manage the queue, and not just size it. Here a Reno flow and a CUBIC flow share a ten-megabit link with a buffer of a thousand packets.":
        "治疗方法是管理队列，而不只是定下它的大小。这里，一个 Reno 流和一个 CUBIC 流共享一条每秒十兆比特的链路，缓冲区有一千个分组。<bookmark mark='a'/>如果路由器只是丢弃放不下的分组，两个流就会一直把缓冲区填满，时时刻刻都有超过一秒的延迟。<bookmark mark='b'/>随机早期检测，也就是 RED，由 Sally Floyd 和 Van Jacobson 在1993年提出。它在队列满之前就随机丢弃分组，平均队长越长丢得越多，于是流会提早退让。延迟降到四分之一秒。但它的调节旋钮取决于链路，所以很少被打开。<bookmark mark='c'/>CoDel 由 Kathleen Nichols 和 Van Jacobson 在2012年提出，一个旋钮也没有。它测量每个分组等了多久。如果连最短的等待时间也在一百毫秒里一直高于五毫秒，它就开始丢包，越丢越快，直到队列排空。平均延迟是三毫秒，原来是一千毫秒。这里的代价是吞吐量，链路百分之八十八的时间在忙，因为两个往返很长的流重新填满得很慢。流多起来，这个损失就消失了。CoDel 和它的后代 fq_codel，如今运行在 Linux 和许多家用路由器里。",
    # ------------------------------------------------------------------ the opening
    "In 1997 Matt Mathis and his colleagues asked this of a Reno flow. The network drops a fraction p of its packets at random. How fast can it go?":
        "1997年， Matt Mathis 和他的同事们对一个 Reno 流提出了这个问题。网络随机丢弃其中比例为 p 的分组。它能跑多快？<bookmark mark='a'/>窗口从峰值的一半爬升到峰值 W，每个往返加一个分组。然后一次丢失把它减半。所以每个锯齿持续 W 除以二个往返。<bookmark mark='b'/>一个锯齿里发出的分组数，就是它下方的面积：W 除以二个往返，平均有四分之三个 W 在途。也就是八分之三乘以 W 的平方。<bookmark mark='c'/>这些分组里有一个是丢失的那个。所以八分之三 W 平方等于 p 分之一，W 等于三 p 分之八的平方根。<bookmark mark='d'/>速率就是每个往返发出的平均窗口。于是得出 Mathis 公式：分组大小除以往返时间，再乘以二 p 分之三的平方根。往返时间加倍，速度就减半。而要靠丢失让速度减半，丢失得是原来的四倍。",
    # ------------------------------------------------------------------ the opening
    "Now make the two flats two users of one link. In 1989 Dah-Ming Chiu and Raj Jain drew it as a picture. The link's capacity is C. User one's rate runs across, and user two's runs up.":
        "现在把两户人家换成一条链路的两个用户。1989年，Dah-Ming Chiu 和 Raj Jain 把它画成了一幅图。链路容量为 C。横轴是用户一的速率，纵轴是用户二的速率。<bookmark mark='a'/>在这条斜线上，两个速率加起来等于 C。链路恰好满载，这叫高效。斜线下方还有余量，上方则是太多。<bookmark mark='b'/>在过原点的四十五度线上，两人得到的一样多：这叫公平。我们想停在两条线的交点。<bookmark mark='c'/>两个用户都看不到对方。每一轮，他们得知的只有一个比特：链路过载了吗？然后每个人按一条规则调整自己的速率。<bookmark mark='d'/>给两者加上同样的量，点就沿一条四十五度线移动。<bookmark mark='e'/>把两者乘以同一个数，点就沿一条过原点的直线移动。这两个事实，就是全部的证明。",
    # ------------------------------------------------------------------ the opening
    "Van Jacobson, at the Berkeley lab, and Mike Karels found the cause and published the cure in 1988. The idea is conservation.":
        "伯克利实验室的 Van Jacobson 和 Mike Karels 找到了原因，并在1988年发表了治疗方法。核心思想是守恒。<bookmark mark='a'/>一个连接平稳运行之后，只有当一个旧分组离开时，才应该放进一个新分组。<bookmark mark='b'/>ACK 就是分组已经离开的证据，所以每个 ACK 放行一个新分组。ACK 以瓶颈交付的速率返回，于是发送方自然和它合上了拍子。<bookmark mark='c'/>如果你重发还在路上的分组，这就被打破了：这正是上一章那个定时器的用处。<bookmark mark='d'/>那么在途的应该有多少？一个新的变量，拥塞窗口，来限制它。在链路可靠的地方，丢失一个分组几乎总是意味着某个队列溢出了。所以一次丢失让窗口减半，而每一个没有丢失的往返增加一个分组。<bookmark mark='e'/>最后是慢启动，用来在一开始把速度提上去。",
    # ------------------------------------------------------------------ the opening
    "We can make it happen. Four flows share a two-megabit link, with round trips of a hundred milliseconds and a queue of thirty packets.":
        "我们可以让它重现。四条流共享一条每秒两兆比特的链路，往返时间一百毫秒，队列能放三十个分组。<bookmark mark='a'/>每条流运行一个 1986 年的 TCP。窗口固定，定时器固定为两百毫秒，一旦超时，就把所有未确认的数据全部重发。我们增大窗口，测量有效吞吐量：真正送到的新数据。<bookmark mark='b'/>起初，有效吞吐量随窗口上升。接着，分组在队列里等待的时间开始超过定时器允许的长度。定时器触发，副本排到了原件后面。<bookmark mark='c'/>有效吞吐量断崖式下跌，跌到一兆比特多一点。链路几乎始终满负荷，而发送方每分钟重传一万一千次，其中大多数分组根本没有丢。我们损失了一半，而不是一千倍，因为我们只有一跳，不是三跳，定时器也温和一些。<bookmark mark='d'/>现在给每个发送方换上 Jacobson 的 TCP。在每一种负荷下，有效吞吐量都是一点九四兆比特：整条链路，减去头部。",
    # ------------------------------------------------------------------ the opening
    "The first TCP kept a running average of the round trips, and waited a fixed multiple of it, called beta, between one point three and two.":
        "最早的 TCP 对往返时间保持一个滑动平均，并等待它的一个固定倍数，叫做 beta，介于一点三和二之间。<bookmark mark='a'/>1988年， Van Jacobson 和 Mike Karels 还跟踪每个样本偏离平均值多远。他们等待的时间是平均值加上四倍偏差。<bookmark mark='b'/>这是两种计时器在我们的样本上的表现。平均值的两倍始终远远高于样本。 Jacobson 的计时器在样本平稳时紧贴着它们，在样本摆动时张开。<bookmark mark='c'/>现在数一数那些在计时器本该触发之后才到达的样本。每一个都是一次不必要的重传。beta 为一点三时有十五次。beta 为二时一次也没有，但在修复一次真正的丢失之前，平均要等将近半秒。 Jacobson 的计时器只过早触发了一次，而等待时间少了三分之一。测量波动，让计时器既安全又迅速，如今的每一个 TCP 仍然这样做。",
    # ------------------------------------------------------------------ the opening
    "There's one more thing a sender must respect: the receiver. If the program reading the data is slow, its buffer fills up.":
        "发送方还必须尊重另一方：接收方。如果读取数据的程序很慢，它的缓冲区就会填满。<bookmark mark='a'/>所以每个 ACK 都携带窗口，说明还能放下多少字节。发送方在途的数据从不超过这个数。这就是流量控制。<bookmark mark='b'/>它也给速度设了上限：每个往返一个窗口，不管链路多快。最初的窗口有十六位，也就是六十四千字节，到法兰克福只允许不到每秒五兆比特。<bookmark mark='c'/>1992年，一个选项让两端可以把它放大，最多放大到二的十四次方倍。要想跨越大洋还跑得快，缓冲区必须和带宽时延积一样大：每秒一百兆比特时是一点三五兆字节。这一切保护的是接收方。保护网络要难得多，那是接下来三章的内容。",
    # ------------------------------------------------------------------ the opening
    "With a window, how many sequence numbers are enough? Say they count up to S and start again. Go-Back-N is correct exactly when the window is at most S minus one. Selective Repeat needs it to be at most half of S.":
        "有了窗口，多少个序列号才够？假设号码数到 S 就从头再来。回退N正确，当且仅当窗口至多为 S 减一。选择重传则要求窗口至多为 S 的一半。<bookmark mark='a'/>为什么是一半？假设接收方刚刚接受了整整一个窗口的 W 个分组，移到了接下来的 W 个，但它的每一个 ACK 都丢了。<bookmark mark='b'/>发送方什么也没听到，于是重发零号分组。如果二 W 大于 S，在接收方的新窗口里，号码已经又轮到了零。于是它把旧分组当成了新数据。<bookmark mark='c'/>如果二 W 至多为 S，旧号码和新号码就永远不会重叠，什么都不会弄错。回退N的接收方只期待一个分组，这就给出 W 加一至多为 S。<bookmark mark='d'/>我们用八个号码测试了边界，每种运行十次。回退N窗口为七：总是正确。为八：从不正确。选择重传窗口为四：总是正确。为五：从不正确。这个界是精确的。",
    # ------------------------------------------------------------------ the opening
    "But that only works if packets arrive in the order they were sent, and the Internet doesn't promise it.":
        "但这只有在分组按发送顺序到达时才行得通，而互联网并不保证这一点。<bookmark mark='a'/>假设零号分组的一个旧副本卡在某个队列里。对话继续进行，接收方又开始期待一个零。旧副本冒了出来，带着正确的比特，被当作新数据交付。<bookmark mark='b'/>我们让五分之一的分组被延迟，重复了这个测试。二十次运行，没有一次正确。第一次在第八个位置出错，六号分组在那里又被交付了一遍。<bookmark mark='c'/>一个比特在一根导线上够用，在一个由队列组成的网络上永远不够。<bookmark mark='d'/>解药是准备很多个序列号，等一个号码再轮到时，携带它的任何旧分组都必然已经消亡。TCP 用三十二位给字节编号，而 IP 的生存时间限定了一个分组能游荡多久。",
    # ------------------------------------------------------------------ the opening
    "Two drivers want to join a busy road. Both are careful, and both pull out when it looks quiet enough.":
        "两位司机想汇入一条繁忙的路。两个人都很小心，都等看上去够空了才开出去。<bookmark mark='a'/>其中一位的挡风玻璃上有雨水，每一道水痕都像一辆车。于是这位等啊，等啊。<bookmark mark='b'/>他们遵守的是同一条规则，谁也没有失礼。<bookmark mark='c'/>可一个马上就开走了，另一个几乎没动。有没有哪条规则，能公平对待他们俩？",
    # ------------------------------------------------------------------ the opening
    "Three drivers take the same car down the same road. It has thirteen bumps in it.":
        "三位司机开着同样的车，走同一条路。路上有十三个颠簸。<bookmark mark='a'/>第一位每到一个颠簸就刹到一半的速度，再慢慢地提起来。<bookmark mark='b'/>第二位也刹车，但提速更快。<bookmark mark='c'/>第三位认定那只是颠簸而已。猜猜他们到终点时差多少。然后看看我们的三次传输。",
    # ------------------------------------------------------------------ the opening
    "Your corner shop sells a few hundred things. A warehouse on the far side of the country has a million.":
        "你家街角的小店卖几百样东西。国家另一头的仓库里有一百万样。<bookmark mark='a'/>可你几乎从不空手而归。你要的是牛奶和面包，别人要的也是。<bookmark mark='b'/>偶尔你需要一样古怪的东西，就得从远处订。<bookmark mark='c'/>一家店可以小到什么程度，还几乎总能说“有”？",
    # ------------------------------------------------------------------ the opening
    "Four people are waiting at a counter. They don't know each other.":
        "四个人在柜台前排队。他们互不相识。<bookmark mark='a'/>第一个人找不到钱包。另外三个人手里攥着正好的零钱，只能等。<bookmark mark='b'/>开四个柜台，一个丢了的钱包就只耽误一个人。<bookmark mark='c'/>多年来，网页的每一块内容都站在这样一条队伍里。多开几个柜台，为什么这么难？",
    # ------------------------------------------------------------------ the opening
    "You're visiting a friend in a huge hospital. The front desk doesn't know which bed. It knows who runs each building: try building C.":
        "你去一家很大的医院看望朋友。前台不知道是哪张床。它知道每栋楼归谁管：去 C 楼问问。<bookmark mark='a'/>C 楼知道自己的各个病区。五病区知道是哪张床。<bookmark mark='b'/>问了三次，而谁也不用保存一份所有病人的名单。<bookmark mark='c'/>可要是走廊里一个穿白大褂的陌生人抢先回答了你呢？你会察觉吗？",
    # ------------------------------------------------------------------ the opening
    "By ten on Saturday, the market has sold out of lemons. The next week they cost a little more.":
        "星期六才到十点，集市上的柠檬就卖光了。下个星期，价钱涨了一点。<bookmark mark='a'/>有些人就少买几个。没有人要求他们这样做。<bookmark mark='b'/>广场上没有人知道全镇需要多少柠檬。可一周一周下来，数量差不多刚好。<bookmark mark='c'/>网络能不能也这样分配它的链路？那就得有个东西来扮演价格。",
    # ------------------------------------------------------------------ the opening
    "Try filling a glass in the dark.":
        "试试在黑暗里把杯子倒满。<bookmark mark='a'/>你可以一直倒，直到手指湿了。这办法每次都灵，每次也都太晚。<bookmark mark='b'/>或者你可以听。水往上升，声音也跟着变高，你能在快到杯口时停下。<bookmark mark='c'/>到目前为止，我们的发送方全都是倒到溢出为止。能不能有一个学会听？",
    # ------------------------------------------------------------------ the opening
    "A doctor sees six patients an hour. The waiting room has one chair, and if that patient is late, the doctor sits idle.":
        "一位医生每小时看六个病人。候诊室只有一把椅子，要是那位病人迟到，医生就闲着。<bookmark mark='a'/>放十把椅子，总会有人等着。<bookmark mark='b'/>那就放三百把。医生还是一小时看六个。可当每把椅子都坐满，最后一位要等五十个小时。<bookmark mark='c'/>椅子很便宜。麻烦恰恰就出在这里。",
    # ------------------------------------------------------------------ the opening
    "You're climbing a ladder, one rung at a time. Every so often you slip, and slide halfway down.":
        "你在爬梯子，一次一级。每隔一阵你就会脚滑，滑到一半的高度。<bookmark mark='a'/>平均下来你会有多高？这和梯子有多长没有关系。<bookmark mark='b'/>要紧的是你多久滑一次，以及每一步要花多久。<bookmark mark='c'/>把这两个数告诉我，不用看你爬，我就能说出你会有多高。",
    # ------------------------------------------------------------------ the opening
    "Two flats share one fuse. One has twelve bulbs burning, the other has two. The gap is ten.":
        "两户人家共用一个保险丝。一户亮着十二个灯泡，另一户两个。差距是十。<bookmark mark='a'/>两家都一个一个地继续开灯，所以差距还是十。<bookmark mark='b'/>然后保险丝烧了，两家各关掉一半。不管原来是多少，现在差距是五。<bookmark mark='c'/>谁也没跟谁说过话。这样再来几次，两家最后会怎样？",
    # ------------------------------------------------------------------ the opening
    "The office printer is slow today. Your page doesn't come, so you press print again.":
        "今天办公室的打印机很慢。你的那页没出来，于是你又按了一次打印。<bookmark mark='a'/>其他人也都这么做。现在队列里有一半是副本。<bookmark mark='b'/>打印机因此更慢了，于是大家又按了第三次。<bookmark mark='c'/>它从来没有这么卖力过，可谁也没拿到自己的那一页。1986年，互联网就是这样。",
    # ------------------------------------------------------------------ the opening
    "One of your friends always answers within a minute. After ten, you wonder if your message got lost.":
        "你有个朋友总是一分钟内回消息。过了十分钟，你就会怀疑消息丢了。<bookmark mark='a'/>另一个朋友，一小时到两天都有可能。过了十分钟，你根本不会去想。<bookmark mark='b'/>没有人教过你这些界限。是你自己学会的：看每个朋友通常要多久，以及时快时慢的程度。<bookmark mark='c'/>计算机也得学会同样的事，而且是关于一条它看不见的路。",
    # ------------------------------------------------------------------ the opening
    "Listen to how people use the telephone. Hello? Hello, can you hear me? Yes, can you hear me?":
        "听听人们是怎么打电话的。喂？喂，听得见吗？听得见，你听得见我吗？<bookmark mark='a'/>正事一句没说，已经讲了三句话。<bookmark mark='b'/>然后是：慢一点，我在记。<bookmark mark='c'/>最后是：我说完了。我也说完了。再见。那再见。每一句都有用，而两台计算机之间，一句也少不了。",
    # ------------------------------------------------------------------ the opening
    "You're building a house, and the brickyard is two hours away.":
        "你在盖房子，砖厂在两小时车程之外。<bookmark mark='a'/>一辆卡车送来一车，开回去，再拉下一车。一天里大部分时间，没有人在砌砖。<bookmark mark='b'/>于是你让十辆卡车同时上路，一辆接一辆。现在砖就不断了。<bookmark mark='c'/>接着第三辆抛锚了。你是只重新要这一车，还是连它后面的也全部重要一遍？",
    # ------------------------------------------------------------------ the opening
    "You're reading your uncle a recipe down a crackling phone line. After each step he says yes.":
        "电话线路噼啪作响，你在给舅舅念菜谱。每念一步，他就说一声“好”。<bookmark mark='a'/>这一次你什么也没听见。是他没听到那一步，还是你没听到那声“好”？你分不出来。<bookmark mark='b'/>于是你又说了一遍：加一勺盐。<bookmark mark='c'/>要是他第一次就听见了，汤里现在就有两勺。",
    # ------------------------------------------------------------------ the opening
    "Tear a novel into pages, and post every page on its own.":
        "把一本小说撕成一页一页，每一页单独寄出去。<bookmark mark='a'/>有些星期二到。有些星期四到，顺序全乱。两页始终没来，第九十页来了两次。<bookmark mark='b'/>你朋友想看的是故事。门垫上却只有一堆纸。<bookmark mark='c'/>互联网就是这样的邮局。谁来把书重新拼好？",
    # ------------------------------------------------------------------ the opening
    "In October 1986 two buildings in Berkeley, a few hundred yards apart, could hardly talk to each other. Their link usually carried thirty-two thousand bits a second. Now it carried forty. A page of text would have taken minutes.":
        "1986年10月，伯克利的两栋楼相距几百码，却几乎没法互相通话。它们之间的链路平常每秒传三万二千比特，现在只有四十。一页文字要传好几分钟。<bookmark mark='a'/>线路没有断。它忙得满满当当。<bookmark mark='b'/>里面塞满了早已送达的消息的副本。每台计算机听不到回音，就把所有东西再发一遍，把堵塞弄得更糟。<bookmark mark='c'/>年轻的互联网被自己的急躁噎住了。<bookmark mark='d'/>救了它的是一条规则，每台计算机各自遵守，没有人指挥。你的手机此刻就在遵守它。",
    # ------------------------------------------------------------------ s01_hook
    "The thirty novels we have been counting all series live,":
        "我们整个系列都在统计的那三十部小说，这一次存放在法兰克福的一台服务器上。旧金山的 Pebble 1 去取它们：二十五兆字节，一万七千个分组，路径的往返时间是一百零八毫秒，还有每秒一百兆比特的余量可用。"
        "<bookmark mark='a'/>这条路径并不完美。每一千个分组里就有一个在途中丢失，而 IP，正如我们上次看到的，对此什么也不做。<bookmark mark='b'/>我们的 TCP 把它们取了三次，"
        "用三种不同的规则决定发送多快。Reno，1990 年的规则，用了三十五秒。CUBIC，Linux 上的默认规则，二十四秒。BBR，Google 2016 年的规则，三秒。<bookmark mark='c'/>"
        "物理允许的极限是二点二秒：以每秒一百兆比特传完这些字节，再加上发出请求所需的往返。<bookmark mark='d'/>同样的字节，同样的链路，同样的丢失。为什么一种规则比另一种慢十一倍？而在一个会丢失、重排、"
        "复制分组的网络上，任何东西又是怎么完整、按序地到达的？",
    "Here is what each did. The height is each sender's window,":
        "下面是它们各自的表现。高度是每个发送方的窗口，也就是它允许在途的最多分组数：已发送但尚未被确认，用对数刻度表示。要让每秒一百兆比特的链路在一百零八毫秒的往返里一直忙着，大约需要九百个分组同时在途：这就是管道。"
        "<bookmark mark='a'/>Reno 朝它爬升，每个往返加一个分组，每次丢失就把窗口减半。在每一千个分组丢一个的情况下，它永远接近不了。<bookmark mark='b'/>CUBIC 爬得更快，"
        "沿着一条三次曲线。<bookmark mark='c'/>BBR 完全不理会丢失。它测量管道，把它填满，然后待在那里。每一种都是关于“丢了一个分组意味着什么”的一套理论，而这一部分会把它们全部搭建出来。",
    "This is Part 37 of Computer Science, Built: Networks,":
        "这是计算机科学，从零搭建，第37部分：网络，可靠的对话。<bookmark mark='a'/>我们从零搭建可靠传输，证明它需要多少个序列号，然后搭建 TCP：它的握手，它的确认，以及能学会往返时间的计时器。"
        "我们重现 1986 年十月的那次崩溃，当时互联网的吞吐量跌了一千倍；还有它的解药，加性增、乘性减，我们会证明它是公平的。我们从丢失率推导出一条 TCP 流的吞吐量，看着队列膨胀，认识 CUBIC 和 BBR，"
        "以及那条定理：TCP 其实在悄悄地求解一个优化问题。然后我们往上爬：名字，网页，以及缓存。",
    # ------------------------------------------------------------------ s02_transport
    "Chapter one. The transport problem.":
        "第一章。传输问题。",
    "Send ten thousand numbered datagrams across a channel like":
        "在一个像互联网那样的信道上发送一万个编了号的数据报：百分之一的丢失，偶尔的重复，还有少数分组被扣在某个队列里，让后发的分组超过去。<bookmark mark='a'/>这是最先到达的二十个。"
        "十二号被另外七个分组超了过去。<bookmark mark='b'/>一万个里，一百零九个始终没有到达，十八个到了两次，两百八十四个比一个后发的分组到得还晚。<bookmark mark='c'/>"
        "这就是 IP 承诺的全部：尽力而为。队列溢出就丢弃；损坏的帧通不过 CRC 校验，被扔掉；路由在传输中途改变；无线电漏收了某一帧的确认，就把那一帧再发一遍。<bookmark mark='d'/>"
        "一个读文件或者读网页的程序，想要的是完全不同的东西：一个字节流，每个字节都在，恰好一次，按顺序。在这之上把它建出来，就是传输层的工作。",
    "First, the simplest thing a transport adds. An IP address":
        "先看传输层添加的最简单的东西。IP 地址命名一台机器，但一台机器上运行着许多程序。<bookmark mark='a'/>端口号，十六位，命名的是程序：网页服务器是四四三，域名服务是五十三，远程登录是二十二。"
        "操作系统读出端口，把数据交给正在监听它的那个程序。<bookmark mark='b'/>于是一次对话由四个数命名：两个地址和两个端口。你的浏览器为每个连接挑一个新的源端口，"
        "所以许多标签页可以和同一台服务器交谈而不会混淆。<bookmark mark='c'/>UDP，David Reed 和 Jon Postel 在 1980 年提出的用户数据报协议，恰好只加了这个，外加一个校验和："
        "八个字节的头部，没有任何承诺。DNS、视频通话和游戏用的就是它；而且我们在最后会看到，最新的网页协议也建立在它之上。",
    "TCP, the transmission control protocol, makes the other":
        "TCP，传输控制协议，订立的是另一份契约。每个字节都会到达，否则程序会被告知连接失败。字节按进去的顺序出来，每个恰好一次。没有消息，只有一个流。<bookmark mark='a'/>它的代价是：数据流动之前要先握手，"
        "每个分组都带二十个字节的头部，还有一个本可以发送、有时却在等待的发送方。<bookmark mark='b'/>再注意是谁在兑现这些承诺：只有两端的两台计算机。中间的路由器对这次对话一无所知，"
        "正如上一部分的端到端论证所说，它们本就不该知道。接下来三章里的一切，都发生在两台机器内部，它们隔着一个不肯帮忙的网络交谈。",
    # ------------------------------------------------------------------ s03_rdt
    "Chapter two. Reliability from scratch.":
        "第二章。从零开始的可靠性。",
    "The simplest protocol that could possibly work. The sender":
        "能行得通的最简单的协议。发送方发出一个分组，并启动一个计时器。<bookmark mark='a'/>接收方收到分组后，回送一个确认，也就是 ACK。ACK 到达时，发送方发送下一个分组。"
        "<bookmark mark='b'/>如果一个分组丢了，就不会有 ACK 回来。<bookmark mark='c'/>计时器到期，发送方把同一个分组再发一遍。<bookmark mark='d'/>"
        "损坏不需要单独处理：校验和能检测出它，损坏的分组被扔掉，于是它就变成了一次丢失。丢失是剩下的唯一故障。只要信道最终总能送达一些东西，重传就能处理它。",
    "ACKs can be lost too. <bookmark mark='a'/> Here the packet":
        "ACK 也可能丢。<bookmark mark='a'/>这里分组到达了，但它的 ACK 没有。发送方的计时器到期，于是它再次发送这个分组。<bookmark mark='b'/>在接收方看来，这和下一个分组一模一样。"
        "没有更多信息，它就会把同样的数据交付两次。<bookmark mark='c'/>解决办法是给分组编号。在停等协议中，接收方只会在刚收到的分组和下一个分组之间拿不准，所以一个比特就够了：分组依次编号为零、一、零、一。"
        "这就是交替位协议，由英国国家物理实验室的 Bartlett、Scantlebury 和 Wilkinson 于 1969 年发表。<bookmark mark='d'/>接收方确认它收到的那个比特，"
        "并且只有当分组的比特正是它期待的下一个时，才把分组往上交。<bookmark mark='e'/>我们测试了它：二十次运行，每次五百个分组，每十个分组或 ACK 丢一个。每一次运行都恰好交付了零到四百九十九，每个一次，"
        "按顺序。",
    "That proof of correctness assumed something the Internet":
        "那个正确性证明假设了一件互联网并不提供的事：分组按发送的顺序到达。<bookmark mark='a'/>假设一个比特为零的分组，它的一个旧副本被耽搁在某个队列里。与此同时对话继续进行，接收方又开始期待比特零。"
        "旧副本到了，带着正确的比特，被当作新数据交付。<bookmark mark='b'/>我们让五分之一的分组被延迟，重复了这个测试。二十次运行，没有一次正确；第一次在第八个位置出错，把六号分组又交付了一遍。"
        "<bookmark mark='c'/>一个比特在一根导线上够用，在一个由队列组成的网络上永远不够。<bookmark mark='d'/>解药是很多个序列号，多到一个号码只有在任何携带它的旧分组都必然已经消亡之后，"
        "才会被重用。TCP 用三十二位给字节编号，而 IP 的生存时间限定了一个分组能游荡多久。",
    "Stop-and-wait is correct, and hopeless. <bookmark mark='a'/>":
        "停等协议是正确的，也是无望的。<bookmark mark='a'/>记分组长度为 L，链路速率为 R。发送需要 L 除以 R 的时间；然后发送方要闲坐整整一个往返，等待。链路忙碌的时间比例，是 L 除以 R，"
        "再除以往返时间加上 L 除以 R。<bookmark mark='b'/>我们的模拟器在每一种链路速度下都和公式吻合到四位数字：十分之一，百分之一，千分之一。链路越快，情况越糟。<bookmark mark='c'/>"
        "横跨大西洋，每秒一吉比特，一个分组发送只需十二微秒，确认却要一百零八毫秒。停等协议只用了链路的万分之一：一千兆比特里，只用了零点一兆比特。<bookmark mark='d'/>唯一的出路是不等待：同时让许多分组在途。",
    # ------------------------------------------------------------------ s04_windows
    "Chapter three. Sliding windows.":
        "第三章。滑动窗口。",
    "Instead of one packet at a time, allow W packets to be sent":
        "不再一次一个分组，而是允许 W 个分组已发送而尚未确认：在流上开一个窗口。<bookmark mark='a'/>发送方发出前六个，然后等待。随着零、一、二的 ACK 回来，窗口向前滑动，六、七、八被发了出去。"
        "稳定的 ACK 流，驱动着稳定的分组流。<bookmark mark='b'/>现在一个往返里发送方发出 W 个分组而不是一个，所以利用率大了 W 倍，直到达到一。<bookmark mark='c'/>要填满管道，"
        "窗口必须覆盖整整一个往返的发送量：也就是上一部分的带宽时延积。横跨大西洋，每秒一吉比特，那就是九千个分组同时在途。",
    "With many packets in flight, what happens when one is lost?":
        "有许多分组在途时，丢了一个会怎样？有两种经典的回答。<bookmark mark='a'/>回退N让接收方保持简单。它只接受按序的下一个分组，丢弃缺口之后的一切，并一遍又一遍地确认截至最后一个完好分组的全部内容。"
        "发送方的计时器到期时，它就回退，重发丢失的分组以及之后的每一个分组。<bookmark mark='b'/>选择重传让接收方多干些活。它把缺口之后到达的分组缓存起来，并逐个确认。发送方只重发丢失的那个分组，等它到达，"
        "接收方就把整段一次交付。TCP 起初接近回退N，后来借助选择确认，转向了选择重传。",
    "We measured both, on a channel with a hundred-millisecond":
        "我们在一个往返一百毫秒、每秒一千个分组的信道上测量了两者。<bookmark mark='a'/>没有丢失时，两者都和公式完全一致：窗口翻倍，利用率就翻倍，直到一百二十八个分组填满管道。"
        "<bookmark mark='b'/>有百分之二的丢失时，随着窗口增大，回退N就垮了。每一次丢失都要扔掉一整个窗口的好分组：在窗口为一百二十八时，为了两千个分组，它发了将近五千次重传。"
        "<bookmark mark='c'/>选择重传只重发丢掉的，八十八个分组，表现好了三倍。但两者在每次丢失后都仍然要停顿整整一个超时，等着确定真的丢了。TCP 的回答，快速重传，将会把几个后来的 ACK 当作丢失的证据，"
        "而不必等计时器。",
    "With a window, how many sequence numbers are enough? With":
        "有了窗口，多少个序列号才够？序列号取模 S 时，回退N正确，当且仅当窗口至多为 S 减一；选择重传正确，当且仅当窗口至多为 S 的一半。<bookmark mark='a'/>下面说明为什么是一半。"
        "假设接收方刚刚接受了零到 W 减一号分组，把窗口移到了 W 到二 W 减一，但它的每一个 ACK 都丢了。<bookmark mark='b'/>发送方什么也没听到，于是重发零号分组。如果二 W 大于 S，"
        "号码零就和 S 相同，而 S 落在接收方的新窗口里，于是接收方把一个旧分组当作新数据接受了。<bookmark mark='c'/>如果二 W 至多为 S，发送方可能发送的号码和接收方可能期待的号码就永远不会重叠，"
        "于是什么都不会被误判。回退N的接收方只期待一个分组，这就给出 W 加一至多为 S。<bookmark mark='d'/>我们用三位的序列号，也就是 S 等于八，测试了边界，每种运行十次。回退N窗口为七：总是正确；为八："
        "从不正确。选择重传窗口为四：总是正确；为五：从不正确。这个界是精确的。",
    # ------------------------------------------------------------------ s05_tcp
    "Chapter four. TCP.":
        "第四章。TCP。",
    "TCP is those ideas, engineered. Its header is twenty bytes.":
        "TCP 就是把这些想法工程化。它的头部有二十个字节。<bookmark mark='a'/>端口，和 UDP 一样。然后是一个三十二位的序列号，它数的是字节而不是分组：这个报文段的第一个字节在流中的位置。"
        "<bookmark mark='b'/>确认号是累积的：它指出接收方期待的下一个字节，也就说明了此前的一切都已到达。一个选项，选择确认，补充缺口之后已收到的数据块，这就给了发送方选择重传所需的信息。"
        "<bookmark mark='c'/>标志位用来打开、确认、关闭和重置连接，窗口字段则说明接收方还能再缓存多少。<bookmark mark='d'/>一个连接同时双向传送数据，所以每个报文段都能在一个方向上携带数据，"
        "同时为另一个方向携带确认。",
    "Before any data, the two ends must agree on where each":
        "在任何数据之前，两端必须就每个流从哪里开始达成一致。<bookmark mark='a'/>客户端发送一个报文段，带着 SYN 标志和它的初始序列号 x。<bookmark mark='b'/>"
        "服务器回复它自己的 SYN、它自己的号码 y，以及对 x 加一的确认。<bookmark mark='c'/>客户端确认 y 加一，并且可以在同一个报文段里发出它的请求。<bookmark mark='d'/>"
        "每个初始号码都是随机选的，这样，同样两个端口之间某个早先连接的迟到报文段，或者一个看不到流量的人伪造的报文段，就不太可能落进窗口里。<bookmark mark='e'/>代价是时间。"
        "响应的第一个字节在 SYN 发出两个往返之后才到达：到法兰克福是两百一十六毫秒，而这还没算上建立加密。这一部分的最后一章，讲的就是如何去掉这些往返。",
    "The handshake has a weakness, exploited in 1996 against":
        "握手有一个弱点，1996 年被人用来攻击纽约的互联网服务商。服务器必须记住每一个已经发来 SYN、但还没发来最后那个 ACK 的连接。<bookmark mark='a'/>攻击者从伪造的地址发送 SYN，"
        "这些地址永远不会回答。半开连接的表只有几百个条目，几秒钟就被填满，真正的客户端被拒之门外。<bookmark mark='b'/>Dan Bernstein 的回答是什么都不记。服务器把它需要的状态，"
        "放进客户端必须送回的那个号码里：它自己的初始序列号。<bookmark mark='c'/>五位表示时间，三位表示客户端请求的分组大小，二十四位是对地址、端口和时间的带密钥哈希。这里是一个，按 Linux 的方式构造。"
        "<bookmark mark='d'/>当最后的 ACK 带着这个号码加一回来时，服务器重新计算哈希。如果匹配，说明客户端确实收到了 SYN+ACK，连接直到这时才被创建。一个看不到回复的伪造者，猜不中二十四位。",
    "Closing takes four segments, because each direction closes":
        "关闭需要四个报文段，因为每个方向各自关闭。<bookmark mark='a'/>客户端发送 FIN：它没有更多要说的了。服务器确认，可能继续发送，最终发出它自己的 FIN，客户端再确认。"
        "<bookmark mark='b'/>然后，先关闭的一方做了一件奇怪的事：它等待。在两倍最大报文段寿命的时间里，它保留着这个连接的四个数。如果它的最后一个 ACK 丢了，服务器会重发 FIN，并且必须得到回答；"
        "而这个连接的任何游荡报文段都必须先消亡，否则一个地址和端口都相同的新连接可能会把它误认为自己的。这又是交替位协议的那种失败，这次靠时间来防止。<bookmark mark='c'/>在 Linux 上这段等待是六十秒，"
        "所以一个向同一台服务器打开许多短连接的客户端，大约在每秒五百五十个连接时就会耗尽端口号，这就是繁忙的服务要复用连接的原因。",
    "One more thing a sender must respect: the receiver. If the":
        "发送方还必须尊重另一方：接收方。如果读取数据的程序很慢，它的缓冲区就会填满。<bookmark mark='a'/>所以每个 ACK 都携带窗口：接收方还有多少字节的空间。发送方在途的数据从不超过这个数。这就是流量控制，"
        "保护的是接收方。<bookmark mark='b'/>它也给速度设了上限：每个往返至多一个窗口，不管链路多快。最初的头部给窗口十六位，也就是六十四千字节，到法兰克福只允许不到每秒五兆比特。"
        "<bookmark mark='c'/>1992 年，一个选项让两端可以把窗口放大，最多放大到二的十四次方倍。跨越大洋的快速传输，需要一个和带宽时延积一样大的缓冲区：每秒一百兆比特时是一点三五兆字节。"
        "保护网络而不是接收方，是一个难得多的问题，它就是接下来三章的内容。",
    # ------------------------------------------------------------------ s06_rtt
    "Chapter five. Timers that learn.":
        "第五章。会学习的计时器。",
    "A sender that retransmits must decide how long to wait. Too":
        "一个会重传的发送方必须决定等多久。太短，它就会重发那些只是被耽搁了的分组，给一个本已很慢的网络增加流量。太长，每一次丢失都要付出一段漫长的沉默。<bookmark mark='a'/>合适的等待时间取决于往返时间，"
        "而往返时间并不是常数。这是一条从旧金山到法兰克福的流，它与另外五条随时间陆续加入的流共享一个瓶颈。它的往返时间从光在光纤中走的一百零八毫秒起步，随着队列堆积，一路攀升，超过三百毫秒。计时器必须一边运行，"
        "一边从样本中学会这一点。",
    "The original TCP specification kept a smoothed average of":
        "最初的 TCP 规范对样本保持一个平滑平均值，并等待它的一个固定倍数 beta，beta 介于一点三和二之间。<bookmark mark='a'/>1988 年，"
        "Van Jacobson 和 Mike Karels 还对每个样本偏离均值的程度保持一个平滑平均，等待的时间是均值加上四倍偏差。<bookmark mark='b'/>这是两种计时器在我们的样本上的表现。"
        "固定的两倍始终远远高于样本。Jacobson 的计时器在样本平稳时紧贴着它们，在样本摆动时张开。<bookmark mark='c'/>数一数那些在计时器本该触发之后才到达的样本，每一个都是一次不必要的重传。"
        "beta 为一点三时，十五次。beta 为二时，一次也没有，但它在恢复一次真正的丢失之前，平均要等将近半秒。Jacobson 的计时器只过早触发了一次，而等待时间少了三分之一。正是测量方差，让计时器既安全又迅速；"
        "同一个估计器至今仍在每一个 TCP 里运行。",
    "One trap remains. <bookmark mark='a'/> A segment is lost,":
        "还剩一个陷阱。<bookmark mark='a'/>一个报文段丢了，计时器触发，它被再发一次。一个 ACK 到了。它回答的是第一个副本，还是第二个？如果猜错，我们测出的往返时间不是太长，就是太短。"
        "<bookmark mark='b'/>Phil Karn 在编写业余无线电分组软件时，和 Craig Partridge 一起在 1987 年提出了解决办法：不从被重传过的报文段取样；而且计时器每触发一次，就把它加倍，"
        "直到一个干净的样本到来。<bookmark mark='c'/>这又是以太网的指数退避。一个总是不回答的网络，会被越来越耐心地询问。<bookmark mark='d'/>"
        "现代的 TCP 还会给每个报文段打上发送时间的时间戳，接收方回显这个时间戳，这就彻底消除了歧义。",
    # ------------------------------------------------------------------ s07_collapse
    "Chapter six. Congestion collapse.":
        "第六章。拥塞崩溃。",
    "Back to Berkeley. In October 1986, the link between the Lawrence Berkeley":
        "回到伯克利。1986 年 10 月，劳伦斯伯克利实验室和加州大学伯克利分校之间的那条链路，两地相距四百码，中间隔着三台路由器，平时每秒能传三"
        "十二千比特。<bookmark mark='a'/>后来，一连好几天，它每秒只传四十比特。下降了一千倍，而链路并没有闲着：它们忙"
        "得满满当当。<bookmark mark='b'/>当时的每一个 TCP，都以接收方允许的最快速度发出整个窗口，完全不考虑中间的"
        "网络。路由器里的队列溢出，丢弃分组。重传定时器没有把分组在队列里等待的时间算进去，于是对那些只是被耽搁了的分组也触发了超时。链路"
        "里塞满了并没有丢失的分组的副本，每一个副本都让队列更长，让下一次超时更可能发生。John Nagle 早在两年前就预言了这件事，"
        "还给它起了名字：拥塞崩溃。",
    "We can make it happen. Four flows share a two-megabit link,":
        "我们可以让它重现。四条流共享一条每秒两兆比特的链路，往返时间一百毫秒，队列能放三十个分组。"
        "<bookmark mark='a'/>每条流运行一个 1986 年的 TCP：固定的窗口，固定的两百毫秒定时器，一旦超时，就把"
        "所有还没确认的数据全部重发。我们逐步增大窗口，测量有效吞吐量，也就是新数据被交付的速率。<bookmark mark='b'/>"
        "总窗口还小的时候，有效吞吐量随它上升。接着，窗口比管道大出太多，分组在队列里等待的时间超过了定时器允许的长度：定时器触发，正在等"
        "待的分组的副本又排到了它们后面。<bookmark mark='c'/>有效吞吐量断崖式下跌，跌到一兆比特多一点，而链路几乎始终"
        "满负荷，每分钟承载一万一千次重传，其中大多数分组根本没有丢。我们的崩溃是百分之五十，而不是一千倍，因为我们只有一跳，不是三跳，定"
        "时器也温和一些。<bookmark mark='d'/>现在把每个发送方换成 Jacobson 的 TCP。在每一种负荷下，有效"
        "吞吐量都是一点九四兆比特：正好是链路的容量，减去头部。",
    "Van Jacobson, at the Berkeley lab, and Mike Karels diagnosed":
        "Van Jacobson 当时在伯克利实验室，他和 Mike Karels 诊断出了这次崩溃，并在 1988 年发表了治疗方法。"
        "核心思想是守恒。<bookmark mark='a'/>一个处于平衡状态的连接，只有当一个旧分组离开网络时，才应该放进一个新分组"
        "。<bookmark mark='b'/>ACK 就是分组已经离开的证据，所以每个 ACK 放行一个新分组。ACK 以瓶颈交付的"
        "速率返回，于是发送方的节奏自动变成了瓶颈的节奏。<bookmark mark='c'/>如果分组还在网络里就被重发，守恒就被打破"
        "了：这就是上一章那个定时器的用处。<bookmark mark='d'/>此外，还必须找到合适的在途数据量。一个新的变量，拥塞窗"
        "口，来限制它。在由可靠链路组成的网络里，丢失一个分组几乎总是意味着某个队列溢出了，所以一次丢失让窗口减半，而每一个没有丢失的往返"
        "让窗口增加一个分组。<bookmark mark='e'/>最后是慢启动，用来在一开始就到达平衡。",
    "Here is our Reno, alone on a ten-megabit link with a":
        "这是我们的 Reno，独自跑在一条每秒十兆比特的链路上，往返时间一百毫秒，缓冲区和管道一样大。"
        "<bookmark mark='a'/>慢启动一点也不慢：每个 ACK 给窗口加一个分组，所以窗口每个往返翻一倍，一、二、四、八"
        "，直到某个队列溢出。<bookmark mark='b'/>从那以后是拥塞避免。每个 ACK 加上窗口分之一，所以窗口每个往返增"
        "长一个分组，一条直线，直到缓冲区再次溢出，窗口减半。<bookmark mark='c'/>而且 Reno 不等定时器：当后面的"
        "三个分组都已被确认，而有一个还没有，就推定那一个已经丢失，立刻重发。这就是锯齿，自 1990 年以来互联网的心跳。缓冲区有一个管"
        "道那么大时，减半永远不会让链路空下来：利用率是百分之九十九。",
    # ------------------------------------------------------------------ s08_aimd
    "Chapter seven. Additive increase, multiplicative decrease.":
        "第七章。加性增、乘性减。",
    "Why should a TCP add one packet per round trip but halve its":
        "为什么 TCP 每个往返只加一个分组，遇到丢失却要把窗口减半？1989 年，Dah-Ming Chiu 和 Raj Jain 用"
        "一幅图给出了回答。设两个用户共享一条容量为 C 的链路。横轴画用户一的速率，纵轴画用户二的速率。"
        "<bookmark mark='a'/>在两个速率之和等于 C 的那条斜线上，链路恰好满载：这叫高效。斜线下方，链路没有用足；上"
        "方则是过载。<bookmark mark='b'/>在过原点的四十五度线上，两人得到相等的份额：这叫公平。目标就在两条线的交点。"
        "<bookmark mark='c'/>两个用户都看不到对方。每一轮，每个人得知的只有一个比特：链路过载了吗？然后每个人按一条规"
        "则调整自己的速率。<bookmark mark='d'/>给两个速率加上同样的量，点就沿一条四十五度线移动。"
        "<bookmark mark='e'/>把两个速率乘以同一个因子，点就沿一条过原点的直线移动。这两个事实，就是全部的证明。",
    "Here are four rules, each started with user one at a tenth":
        "这里有四条规则，每条都从用户一占链路的十分之一、用户二占十分之六开始。<bookmark mark='a'/>加性增、乘性减。每"
        "次增加让点沿四十五度线向上走，直到越线进入过载区；每次减半又把它拉向原点。这条折线一步步逼近公平线，并在目标附近振荡。<"
        "bookmark mark='b'/>加性增、加性减，则沿着同一条四十五度线永远上下滑动。两个用户之间的差距永远不变。<"
        "bookmark mark='c'/>增和减都用乘性，就沿着一条过原点的直线滑动。比例永远不变：用户二始终拿着用户一六倍的份额。"
        "<bookmark mark='d'/>而乘性增、加性减比两者都糟：它把用户一逼到零。<bookmark mark='e'/>用"
        " Jain 公平指数来衡量，份额相等时它等于一，只有 AIMD 达到了一。",
    "The proof fits in four lines. <bookmark mark='a'/> Measure":
        "证明只要四行。<bookmark mark='a'/>用两个速率之差来衡量不公平的程度。<bookmark mark='b'/>"
        "加性增给两者加上同样的量，所以差不变。<bookmark mark='c'/>乘性减把两者都乘以 b，所以差也乘以 b：减半。<"
        "bookmark mark='d'/>增加总会把总和带回过载区，所以减半永远不会停止，经过 k 次之后，差变成原来的 b 的 "
        "k 次方倍：它趋于零。与此同时，总量升到 C，跌到 C 的一半，再升上去：平均是四分之三满，恰好是我们测到的平均负荷。<"
        "bookmark mark='e'/>Chiu 和 Jain 证明了更多：在所有线性规则中，只有加性增、乘性减能从任何起点收敛到"
        "公平和高效。Jacobson 一年前凭工程直觉选中了它；它是唯一的答案。",
    # ------------------------------------------------------------------ s09_mathis
    "Chapter eight. The Mathis formula.":
        "第八章。Mathis 公式。",
    "In 1997 Matt Mathis and his colleagues asked how fast a Reno":
        "1997 年，Matt Mathis 和他的同事们提出一个问题：如果网络随机丢弃一个流中比例为 p 的分组，一个 Reno 流能"
        "跑多快？<bookmark mark='a'/>在稳态下，窗口从某个峰值 W 的一半爬升到 W，每个往返加一个分组，然后一次丢失"
        "把它减半。每个锯齿持续 W 除以二个往返。<bookmark mark='b'/>一个锯齿里发出的分组数，就是它下方的面积：W "
        "除以二个往返，平均窗口是 W 的四分之三。也就是八分之三乘以 W 的平方。<bookmark mark='c'/>这些分组里有一"
        "个是丢失的，所以八分之三 W 平方等于 p 分之一，W 等于三 p 分之八的平方根。<bookmark mark='d'/>速率"
        "就是平均窗口，每个分组一个分组大小，再除以往返时间。于是得出 Mathis 公式：分组大小除以往返时间，再乘以二 p 分之三的平"
        "方根。吞吐量只随丢失率的平方根下降，却与往返时间成反比。",
    "We tested the formula on our own TCP: a single Reno flow, a":
        "我们在自己的 TCP 上检验了这个公式：一个 Reno 流，往返时间一百毫秒，链路远比它能用到的快，在五种丢失率下随机丢包。<"
        "bookmark mark='a'/>在对数坐标轴上，公式是一条斜率为负二分之一的直线，测量点就落在线上。在万分之一的丢失率下，"
        "测得每秒十四点三兆比特，预测值也是十四点三。<bookmark mark='b'/>在更高的丢失率下，我们的流比公式略好一些，因"
        "为它像选择性确认所允许的那样，一次就得知每一个丢失的分组，并在一个往返内恢复好几个。Padhye 和同事们在 1998 年扩展了"
        "这个公式，把超时也纳入进来；当丢失成串出现时，超时就很重要。<bookmark mark='c'/>看看它对长距离意味着什么。横"
        "跨大西洋，往返一百零八毫秒，丢失率千分之一，Reno 被限制在每秒四兆比特，而链路有一百兆。这就是为什么开场那个例子里，"
        "Reno 花了三十五秒。",
    "The formula has a consequence nobody designed. <bookmark":
        "这个公式有一个谁也没有设计过的后果。<bookmark mark='a'/>把两个 Reno 流放到一条每秒二十兆比特的链路上，"
        "一个往返二十毫秒，另一个离得更远。往返相等时，它们平分链路。<bookmark mark='b'/>但窗口每个往返才增长一个分组"
        "，所以近处的流，增长的频率是往返时间为它十倍的流的十倍，而两者遭受的丢包却一样。<bookmark mark='c'/>往返时间"
        "是五倍时，近的流拿到二点三倍。十倍时，拿到三十二倍：比往返时间的倒数还糟，接近往返时间平方的倒数，正如 Lakshman 和 "
        "Madhow 针对共享的尾部丢弃队列所证明的。<bookmark mark='d'/>AIMD 在对等者之间是公平的。在隔壁的用"
        "户和大洋彼岸的用户之间，它并不公平；这也是下一代算法按时钟、而不是按往返次数增长的原因之一。",
    # ------------------------------------------------------------------ s10_buffers
    "Chapter nine. Queues.":
        "第九章。队列。",
    "A router needs a queue, to absorb bursts. How long should it":
        "路由器需要队列，来吸收突发。队列应该多长？我们给一个 Reno 流，在一条每秒十兆比特、往返一百毫秒的链路上，配上从带宽时延积的"
        "十分之一到八倍不等的缓冲区。<bookmark mark='a'/>太小的话，窗口每次减半都会把队列排空，让链路闲置一阵：缓冲区"
        "只有带宽时延积的十分之一时，链路只有百分之七十八的时间在忙。缓冲区等于一整个带宽时延积时，队列从不会完全排空，链路百分之九十九的"
        "时间在忙。这是 1994 年提出的经验法则。<bookmark mark='b'/>再往上，更大的缓冲区根本换不来吞吐量。它换来"
        "的是延迟。基于丢失的 TCP 会一直增大窗口，直到有分组被丢弃，所以给它多大的缓冲区，它就填满多大。缓冲区是带宽时延积的八倍时，"
        "每个分组要在队列里等四百毫秒，往返时间超过半秒。",
    "In 2010 Jim Gettys, at Bell Labs, noticed that his home":
        "2010 年，贝尔实验室的 Jim Gettys 注意到，每当他上传文件，家里的网络就没法用了。"
        "<bookmark mark='a'/>他的有线调制解调器有几百个分组的缓冲区，上行链路大约每秒一兆比特。二百五十六个一千五百字"
        "节的分组，以每秒一兆比特的速度发送，就是三秒。一旦一次上传填满了这个队列，家里发出的每一个分组，一次视频通话、一次按键、一次 "
        "DNS 查询，都要排在它后面等上三秒。<bookmark mark='b'/>他发现到处都是这样：家用路由器、调制解调器、"
        "Wi-Fi 驱动和手机里都是。他把它叫作缓冲膨胀。<bookmark mark='c'/>内存变便宜了，于是缓冲区越来越大，却没"
        "有人注意到：一个按设备可能遇到的最快链路来定尺寸的缓冲区，放在它实际所用的链路上，有好几秒长。",
    "The cure is to manage the queue, not just size it. Here a":
        "治疗方法是管理队列，而不只是定下它的大小。这里，一个一千个分组的缓冲区，由一个 Reno 流和一个 CUBIC 流在一条每秒十兆"
        "比特的链路上共享。<bookmark mark='a'/>用普通的尾部丢弃，两个流把它填满：时时刻刻都有超过一秒的延迟。<"
        "bookmark mark='b'/>随机早期检测，也就是 RED，由 Sally Floyd 和 Van Jacobson 在"
        " 1993 年提出，它在队列满之前就随机丢弃分组，丢弃概率随平均队长上升，于是流会提早退让。延迟降到四分之一秒。但 RED 有一"
        "些取决于链路的调节旋钮，实践中很少被打开。<bookmark mark='c'/>CoDel 由 Kathleen "
        "Nichols 和 Van Jacobson 在 2012 年提出，一个旋钮也没有。它测量每个分组等了多久，如果连最短的等待时间"
        "也在一百毫秒里一直高于五毫秒，它就开始丢包，越丢越快，直到队列排空。平均延迟是三毫秒，而不是一千毫秒。在这里它牺牲了一些吞吐量，"
        "链路百分之八十八的时间在忙，因为两个往返很长的流重新填满得很慢；流多起来，这个损失就消失了。CoDel 和它的后代 "
        "fq_codel，如今运行在 Linux 和许多家用路由器里。",
    "At the other end of the Internet, the backbone, the rule of":
        "在互联网的另一端，也就是骨干网，一个带宽时延积的规则变得很昂贵：在每秒一百吉比特的速率下，四分之一秒的缓冲区，就是每个端口三吉字"
        "节的高速内存。<bookmark mark='a'/>2004 年，Guido Appenzeller、Isaac "
        "Keslassy 和 Nick McKeown 指出，这条规则是针对单个流推导出来的。一个流的窗口会摆动一半。但许多步调不一致的"
        "流各自独立地摆动，它们总和的变化幅度只有大约根号 n 分之一：这就是中心极限定理。所以缓冲区可以缩小到原来的根号 n 分之一。<"
        "bookmark mark='b'/>我们验证了一下。只有一个流时，两条规则是一样的。有六十四个流时，八分之一大小的缓冲区让链路"
        "百分之九十七点五的时间在忙，而完整大小的缓冲区是百分之九十八点五。<bookmark mark='c'/>一条承载一万个流的骨干"
        "链路，只需要原来缓冲区的百分之一，路由器的设计者们注意到了这一点。",
    # ------------------------------------------------------------------ s11_modern
    "Chapter ten. Modern congestion control.":
        "第十章。现代拥塞控制。",
    "On fast, long paths Reno is hopeless: after a single loss on":
        "在又快又长的路径上，Reno 毫无希望：在我们那条每秒一百兆比特的跨大西洋路径上，仅仅一次丢失之后，每个往返加一个分组地爬回去，"
        "要花一分半钟以上。Injong Rhee 和他的学生们把那条直线换成了一条三次曲线。<bookmark mark='a'/>丢失"
        "之后，CUBIC 记住发生丢失时的窗口，降到它的十分之七，然后沿着一条关于时间的三次曲线增长：起初陡峭，接近旧窗口，也就是上次出"
        "问题的地方时变得平缓，然后越过它加速，去探测更多带宽。<bookmark mark='b'/>它的增长取决于时钟，而不是往返的次"
        "数，所以远处的流和近处的流增长得一样快。<bookmark mark='c'/>CUBIC 自 2006 年起就是 Linux "
        "的默认算法，因此也是互联网上大多数服务器的默认算法。",
    "What is the ideal amount of data to have in flight? Plot two":
        "在途数据量的理想值是多少？把两样东西对它作图。<bookmark mark='a'/>低于一个带宽时延积时，管道没有满：交付速率"
        "随在途数据量增长，往返时间只是传播时延。<bookmark mark='b'/>高于它时，速率卡在瓶颈的速率上，每多一个分组，都"
        "只是在队列里等待，拉长往返时间。<bookmark mark='c'/>Leonard Kleinrock 在 1979 年指出"
        "，最佳的工作点是拐点：在途数据恰好是一个带宽时延积，以最小的延迟达到满速率。<bookmark mark='d'/>基于丢失的拥"
        "塞控制没法在那里工作。它唯一的信号是丢失，而丢失只有在缓冲区满了才会发生，所以它活在悬崖边上，在队列的最远端，把整个缓冲区都付作"
        "了延迟。",
    "In 2016 Neal Cardwell, Yuchung Cheng, Van Jacobson and their":
        "2016 年，Neal Cardwell、Yuchung Cheng、Van Jacobson 和他们在 Google 的同事们"
        "发表了 BBR，一种瞄准 Kleinrock 那个点的拥塞控制。它不对丢失做出反应，而是为路径建立一个模型。"
        "<bookmark mark='a'/>瓶颈带宽，被估计为最近十个往返里 ACK 返回的最高速率。"
        "<bookmark mark='b'/>传播时延，是最近十秒里见过的最短往返时间。<bookmark mark='c'/>然后 "
        "BBR 以估计的带宽节拍发送分组，保持大约一个带宽时延积在途，并且每八个往返，用一轮稍微发快一点，看看管道是否变大了，再用下一轮"
        "稍微发慢一点，排掉多出来的那部分。<bookmark mark='d'/>它启动时像慢启动一样翻倍，然后排空积起来的队列；每隔十"
        "秒，它会短暂地清空管道，重新测量时延。这是我们的 BBR 在跨大西洋路径上的窗口：启动时的尖峰，然后稳定在两个管道的上限，"
        "而节拍发送让实际在途的数据保持在大约一个管道，带着那些重新测量造成的凹陷。<bookmark mark='e'/>至于丢失，它根本不把它当作拥塞。",
    "We ran each algorithm alone on the transatlantic path, a":
        "我们让每个算法单独跑在跨大西洋路径上，每秒一百兆比特，缓冲区是一个带宽时延积。<bookmark mark='a'/>在干净的路"
        "径上，三者都填满了管道，大约每秒九十五兆比特。但 CUBIC 让队列平均保持八十毫秒长，BBR 只有八毫秒：同样的吞吐量，十分之"
        "一的延迟。<bookmark mark='b'/>现在随机丢掉千分之一的分组，就像一条嘈杂的无线链路或一根出了故障的电缆那样。"
        "Reno 跌到五点五兆比特，CUBIC 跌到八兆，正如 Mathis 公式所说。BBR 不把随机丢失理解为拥塞，保持在九十五。<"
        "bookmark mark='c'/>Google 把自己的服务器切换到 BBR 时，报告说恰恰在这样的路径上有很大的提升。这就"
        "是开场问题的答案：那十一倍，来自一种关于丢失的分组意味着什么的理论。",
    "The hardest problem in congestion control is not one flow;":
        "拥塞控制里最难的问题不是一个流，而是不同的算法共享一条链路。<bookmark mark='a'/>把 BBR 和 CUBIC "
        "一起放到每秒五十兆比特的链路上。缓冲区浅的时候，BBR 无视那些压制着 CUBIC 的丢失，拿走四十七兆比特，只给 CUBIC "
        "留下一点三。缓冲区是带宽时延积的四倍时，CUBIC 填满队列，BBR 对往返时间的估计被抬高，分成三十比十八。两种情况都不公平。"
        "<bookmark mark='b'/>更早的故事方向正好相反。TCP Vegas 由 Lawrence Brakmo 和 "
        "Larry Peterson 在 1994 年提出，是第一个基于时延的算法：它一看到自己的分组在排队就放慢，在队列里只保持大约四"
        "个分组。单独运行时，它能以几乎空的队列填满链路。和 Reno 在一起时，Reno 不停地填队列，Vegas 只看到时延，于是退让"
        "，结果什么也得不到。<bookmark mark='c'/>礼貌的算法输给了贪婪的算法。所以基于时延的控制，在一个所有者掌控所有"
        "发送方的地方流行开来：在数据中心里，DCTCP 让交换机给分组打标记而不是丢弃，发送方按标记的比例退让，让队列保持极短。<"
        "bookmark mark='d'/>较新版本的 BBR 如今也会对丢失和标记做出反应。",
    # ------------------------------------------------------------------ s12_num
    "Chapter eleven. TCP as an optimization algorithm.":
        "第十一章。作为优化算法的 TCP。",
    "So far we have described congestion control as a set of":
        "到目前为止，我们把拥塞控制描述成一组规则。1997 年和 1998 年，剑桥的数学家 Frank Kelly 问：这些规则在解决"
        "的到底是什么问题？<bookmark mark='a'/>取一个网络：这里是两条串联的链路，每条容量为一，一个穿过两条链路的长流"
        "，以及两个各用一条链路的短流。<bookmark mark='b'/>给每个流一个效用，它是速率的凹函数，表示这个流有多看重带宽"
        "，然后同时选定所有速率，使总效用最大，约束是没有哪条链路承载超过它的容量。这就是网络效用最大化。"
        "<bookmark mark='c'/>当效用是对数函数时，这个解有一个名字：比例公平。只有当某些流获得的百分比收益，超过其他流"
        "的百分比损失时，才提高一个速率。",
    "The problem decomposes, by the duality of Part 23. <bookmark":
        "这个问题可以用第23部分的对偶来分解。<bookmark mark='a'/>给每条链路的容量约束配一个价格：一个拉格朗日乘子。"
        "<bookmark mark='b'/>拉格朗日函数为每条链路加上一项：它的价格乘以它的过载量。"
        "<bookmark mark='c'/>现在看一个流。它在拉格朗日函数里的那部分，是它速率的对数，减去它的速率乘以它路径上的总价"
        "格。它可以独自把这一项最大化：<bookmark mark='d'/>它的最佳速率是路径价格分之一。"
        "<bookmark mark='e'/>再看一条链路。它只需要知道自己的负载：如果送来的流量超过它能承载的，它就把价格调高一点；"
        "如果不足，就调低一点。<bookmark mark='f'/>这就是在对偶问题上的梯度上升。每个流和每条链路都只依据本地信息行动"
        "，而它们合在一起，收敛到全局最优。",
    "We ran it on the two-link network. <bookmark mark='a'/> The":
        "我们在这个双链路网络上运行了它。<bookmark mark='a'/>速率一开始来回摆动，因为价格冲过了头，然后稳定下来：长流"
        "在三分之一，每个短流在三分之二。<bookmark mark='b'/>两条链路最终都满载，价格各为一点五。长流要付两份价格，所"
        "以它得到的速率是短流的一半。<bookmark mark='c'/>对比一下最大最小公平，它让所有人的速率一起上升，直到某条链路"
        "满了：它给三个流各二分之一。比例公平承载的总量更多，三分之五对二分之三，靠的是向长流收取使用两条链路的费用。如果是三条链路串联，"
        "长流得到四分之一。哪种公平是对的，是价值观的问题，不是数学问题；数学能告诉我们的，是某个算法在计算的是哪一种。",
    "And here is the surprise. Real TCPs are this algorithm, in":
        "惊人之处就在这里。真实的 TCP 就是这个算法，只是换了一身装扮。<bookmark mark='a'/>链路的价格是流能观察到"
        "的东西：对 Reno 和 CUBIC 来说，是分组被丢弃的概率；对 Vegas 这样基于时延的算法来说，是分组在队列里花的时间。"
        "<bookmark mark='b'/>每个流根据它路径上的总价格，调整自己的速率。<bookmark mark='c'/>结果"
        "发现，每个算法都在最大化一个特定的效用。正如 Steven Low、Srinivas Kunniyur 和 "
        "Rayadurgam Srikant 所推导的，Reno 的效用大约是负二分之三，除以往返时间的平方与速率的乘积：令它的导数等于"
        "丢失率，就重新得到了 Mathis 公式，而对长往返时间的不公平，就内置在这个效用本身里。"
        "<bookmark mark='d'/>Vegas 让自己固定数量的分组排在队列里，恰好是比例公平的。"
        "<bookmark mark='e'/>没有人是这样设计 TCP 的。工程在先，十年之后，理论才解释了它造出的东西。",
    # ------------------------------------------------------------------ s13_dns
    "Chapter twelve. Names.":
        "第十二章。名字。",
    "Programs name machines by names, not numbers. In the early":
        "程序用名字而不是数字来称呼机器。在早期的 ARPANET 上，每台主机都下载同一个文件，hosts 点 txt，里面列着所有的名字；到 1983 年，这种做法已经无法扩展，于是 Paul Mockapetris 设计了域"
        "名系统。<bookmark mark='a'/>名字构成一棵树。十三个根服务器，由遍布世界的一千多台机器应答，它们知道每个顶级域由谁负责；每个顶级域又知道它下面的每个域由谁负责；而每个域为自己的名字作答。"
        "<bookmark mark='b'/>为了找到 gutenberg 点 org，解析器先问一个根服务器，它把解析器指向点 org 的服务器；再问其中一台，它又指向古腾堡自己的服务器；最后问它们。"
        "<bookmark mark='c'/>答案附带一个生存时间：它可以被缓存多少秒。第一次要三个往返；接下来五分钟，一个也不用。整个系统靠缓存维系，运行在 UDP 之上，每个方向一个数据报。",
    "We gave our resolver a day of lookups: fifty thousand of":
        "我们给解析器一天的查询：五万次，涉及两千个名字，它们的热度按幂律递减，每个名字的生存时间在一分钟到一天之间。<bookmark mark='a'/>百分之五十六由缓存直接回答，一个分组都没有发。其余的平均需要零点八七个往"
        "返，而不是三个，因为来自根和顶级域的指引本身也被缓存了两天。<bookmark mark='b'/>生存时间是一个旋钮。长的让查询变快，让服务器清闲。短的让一个名字能在几秒内搬到新地址，内容分发网络正是这样把每个用户引向"
        "附近的服务器，我们后面会看到。",
    "Caching makes DNS fast, and a poisoned cache makes it":
        "缓存让 DNS 变快，而被投毒的缓存让它变得危险。2008 年，Dan Kaminsky 找到了一种方法，几秒之内就能毒化几乎任何解析器。<bookmark mark='a'/>攻击者向你的解析器询问一个不可能在缓存里的"
        "名字，bank 点 com 下面的一个随机名字。<bookmark mark='b'/>在解析器等待真正答案的时候，攻击者发来伪造的答案，每一个都声称，整个 bank 点 com 的服务器就在攻击者的地址上。"
        "<bookmark mark='c'/>一个回复只要带着查询的十六位标识符，就会被接受。如果真正的答案赢了这场赛跑，攻击者就换一个随机名字再问，再赛一次。<bookmark mark='d'/>每场赛跑伪造一百个答案，期"
        "望的赛跑次数是六百五十六次：大约一分钟。一旦有一次成功，那个解析器的每个用户，访问这家银行的一切，都会被送到攻击者那里。<bookmark mark='e'/>紧急修复由各厂商秘密协调，于 2008 年七月一起发布，它把"
        "每个查询的源端口也随机化了，又多出十六位要猜：要五十天，而不是一分钟。真正的修复是给答案签名，用第30部分的公钥，从根开始一路向下：DNSSEC。",
    # ------------------------------------------------------------------ s14_web
    "Chapter thirteen. The web's transport.":
        "第十三章。网页的传输。",
    "TCP gives one ordered stream. A web page is not one thing.":
        "TCP 提供一条有序的流。而一个网页不是一样东西。<bookmark mark='a'/>它是一个 HTML 文件，再加上它引用的几十个对象：图片、脚本、样式表。我们这个网页有四十个。"
        "<bookmark mark='b'/>最早的网页为每个对象新建一个 TCP 连接，每次都要付出一次握手和一次慢启动。<bookmark mark='c'/>HTTP 一点一让连接保持打开，但每个连接一次只能承载一个请求"
        "，于是浏览器向每个服务器打开六个连接，也就有六次慢启动，六个拥塞控制器彼此竞争。<bookmark mark='d'/>HTTP/2 由 Google 的 SPDY 发展而来，把一切都放到一个连接上。每个对象成为一条编号"
        "的流，各条流的帧交错传送，于是一张小图片不必排在一张大图片后面等。",
    "But the streams are interleaved inside one TCP byte stream,":
        "但这些流是在一条 TCP 字节流内部交错的，而 TCP 按顺序交付字节。<bookmark mark='a'/>丢掉一个分组，这里它属于流二。字节流中在它之后的一切，包括流一、流三和流四的分组，都被接收方扣住，直到空洞被"
        "填上，那是一个往返之后。<bookmark mark='b'/>这四个对象彼此毫无关系，但 TCP 并不知道。<bookmark mark='c'/>这就是上一部分交换机里的队头阻塞，被搬进了传输层：在一条有序的通道上多"
        "路复用，会把每一条流都绑在最慢的那条上。<bookmark mark='d'/>六个独立的连接有六个独立的顺序，所以在有损的路径上，老的 HTTP 一点一可以胜过 HTTP/2。",
    "We measured it: forty-one objects fetched across our":
        "我们测量了它：四十一个对象，穿过我们一百零八毫秒的路径取回，每个丢包率各做两百次，记录每个对象何时变得可用。<bookmark mark='a'/>HTTP 一点一的六个连接把链路分成六份，并行发送。在我们的模型里它们表"
        "现不错，因为模型省略了它们的六次握手和六次慢启动，而在实践中，这些让它们付出沉重的代价。<bookmark mark='b'/>一个连接上的 HTTP/2，在什么都不丢的时候和任何方案一样好，但每一次丢失都会让每一条流停"
        "顿，在百分之五的丢包率下，它的均值从两百零九毫秒攀升到三百三十六毫秒。<bookmark mark='c'/>第三条线保留了流，但给每条流各自的顺序，于是一次丢失只耽搁它所属的那条流：在百分之五时是两百二十七毫秒。那就是"
        " QUIC。",
    "Why not fix TCP? Because TCP lives in every operating system":
        "为什么不修好 TCP？因为 TCP 活在每一个操作系统的内核里，而它的头部被遍布互联网的防火墙和其他盒子读取，甚至改写，这些盒子会弄坏任何新东西。TCP 已经僵化了。于是 Jim Roskind 和 Google 的团队"
        "在 UDP 之上构建了一个新的传输协议，因为每个盒子都会原封不动地放行 UDP。它在 2021 年标准化为 QUIC，如今承载着网页流量的很大一部分。<bookmark mark='a'/>它把传输层和 TLS，也就是第"
        "30部分的加密，合二为一。一个新连接在发出请求之前只需要一个往返，而不是两三个；而回到一个已经认识的服务器的客户端，可以在第一个分组里就发出请求。<bookmark mark='b'/>在内部，它有顺序彼此独立的流，还有"
        "和 TCP 很像的丢失恢复与拥塞控制，但每个分组，包括重传的分组，都会得到一个新的编号，所以 Karn 的歧义消失了。<bookmark mark='c'/>几乎所有内容都是加密的，连头部的大部分也是，所以没有任何中间盒"
        "能开始依赖它。<bookmark mark='d'/>一个连接由一个标识符来命名，而不是由地址和端口，所以一部手机从 Wi-Fi 走到蜂窝网络上，仍能保住它的连接。<bookmark mark='e'/>而且它运行在普通"
        "程序里，所以它能和浏览器一样快地演进。",
    # ------------------------------------------------------------------ s15_cdn
    "Chapter fourteen. Caches at the edge.":
        "第十四章。边缘的缓存。",
    "Everything in this part says that distance is expensive.":
        "这一部分的一切都在说：距离是昂贵的。吞吐量与往返时间成反比，每次握手都要花掉若干个往返。<bookmark mark='a'/>所以最便宜的优化，就是把路径变短。内容分发网络，从 1998 年的 Akamai 开始，把热"
        "门内容的副本放在靠近用户的成千上万个地方。<bookmark mark='b'/>把用户引向附近的副本有两种方式：通过 DNS，用附近站点的地址回答每个解析器，并设置很短的生存时间；或者通过任播，从每个站点通告同一个地址"
        "，让 BGP 把每个用户路由到最近的那个站点。<bookmark mark='c'/>附近的缓存回答不了的请求，会回到源站。所以问题在于，一个小缓存能回答多少，而这取决于人们请求什么。",
    "In 1935 George Kingsley Zipf noticed that in any long text,":
        "1935 年，George Kingsley Zipf 注意到，在任何一篇长文本里，第 k 常见的词，出现次数大致与 k 分之一成正比。我们可以在整个系列一直在数的那些小说上验证它。"
        "<bookmark mark='a'/>四百六十万个词，五万八千个不同的词；最常见的是 the、and、to、of、a。把每个词的次数对它的排名作图，两个轴都取对数刻度。<bookmark mark='b'/>这些点落在"
        "一条直线上。在排名十到一万之间拟合，斜率是负一点二二。<bookmark mark='c'/>对网页对象的请求遵循同一类定律，正如 Lee Breslau 和同事们在 1999 年测量到的，指数略小于一：少数对象被不断请"
        "求，而一条长尾几乎从来没人要。正是这个形状，让缓存起作用。",
    "Treat each word of the novels, in order, as a request, and":
        "把小说里的每个词，按顺序当作一个请求，在它前面放一个缓存，保留最近用过的词：最近最少使用替换，就像第9部分那样。<bookmark mark='a'/>一个一千词的缓存，不到词汇量的百分之二，回答了百分之七十九的请求。这"
        "就是齐普夫定律在起作用。<bookmark mark='b'/>2002 年，Hao Che 和同事们找到了一种简单而准确的方法，在请求彼此独立时预测 LRU 缓存的命中率：每个对象在缓存里停留大约相同的特征时间 T，T"
        " 的取值使缓存中对象的期望个数等于缓存的大小。<bookmark mark='c'/>在这里，这个公式低估了，最多低十个百分点。原因就在文本里：词不是独立的抽样。whale，鲸，这个词成串出现，集中在讲鲸的那些章节里，而"
        "最近性抓住了这一点，就像它抓住真实网络流量中某样东西突然走红时的突发一样。到一万个词时，LRU 与最常见词的最佳静态选择不相上下。",
    # ------------------------------------------------------------------ s16_ourtcp
    "Chapter fifteen. The novels, over our TCP.":
        "第十五章。那些小说，经由我们的 TCP。",
    "Back to the hook. Our TCP fetches the twenty-five megabytes":
        "回到开场的问题。我们的 TCP 从法兰克福取回二十五兆字节的那些小说，链路是每秒一百兆比特，往返一百零八毫秒，缓冲区是一个管道的大小，随机丢包率是千分之一。这是前五秒。<bookmark mark='a'/>三者都从慢启"
        "动开始，每个往返翻一倍：大约十个往返，也就是一秒钟，才填满管道。<bookmark mark='b'/>Reno 和 CUBIC 还没填满，就被第一次随机丢失打了下来，然后 Reno 以每个往返一个分组的速度慢慢爬回来。"
        "CUBIC 的曲线爬得更快，又被打了下来。<bookmark mark='c'/>BBR 的启动冲过了头，几乎到了三个管道，溢出缓冲区，自己丢掉了一千五百个分组，它不减速地把它们重发；然后它排空队列，稳稳地待在管道上，直"
        "到小说传完，用时三点二秒。",
    "Here is the account. <bookmark mark='a'/> Twenty-five":
        "这是这笔账。<bookmark mark='a'/>两千五百万字节，一万七千个分组，其中十三个随机丢失。<bookmark mark='b'/>Reno 用了三十五秒，三百二十个往返，只重发了十三个分组。CUBIC 用了"
        "二十四秒。BBR 用了三点二秒，二十九个往返，重发了一千六百个分组，几乎全是被它自己的启动阶段丢掉的。物理允许的是二点二秒。<bookmark mark='c'/>最后一列是关键。在同一条路径上，如果没有随机丢失，三者都"
        "用三点二秒：十几个往返的慢启动，然后就是满管道。这整整十一倍的差距，全都来自每个算法如何解读十三个丢失的分组。Reno 把每一个都读作队列已满，于是减半；在丢失只是噪声的路径上，这是错误的理论，它要付出三十秒的代价。",
    "The ledger gets row fourteen. <bookmark mark='a'/> The":
        "账本添上第十四行。<bookmark mark='a'/>那些小说，经由我们的 TCP，用 Linux 上默认的 CUBIC，从法兰克福取回，用时二十四秒，然后像第十二行那样在 PebbleOS 下计数，不到三秒。"
        "<bookmark mark='b'/>总共二十七秒，其中百分之九十是网络。在这个系列里第一次，限制作业的不是计算：而是距离。<bookmark mark='c'/>用 BBR，取回只要三秒；用 Reno，要三十五秒。接"
        "下来的几部分会把作业分摊到许多台机器上，而它们每一台和别的机器交谈时，都要付这笔过路费。",
    # ------------------------------------------------------------------ s17_frontier
    "Chapter sixteen. Frontier: can congestion control be fair?":
        "第十六章。前沿：拥塞控制能做到公平吗？",
    "Half a century after the alternating bit, congestion control":
        "在交替位协议之后半个世纪，拥塞控制仍有悬而未决的问题，而在 2022 年，它得到了一个不可能性定理。<bookmark mark='a'/>为了让队列保持短小，现代算法对时延作出反应，而不是等待丢包。每一种算法在稳态下，"
        "都把排队时延保持在某个小范围之内。<bookmark mark='b'/>但有些时延与拥塞毫无关系。Wi-Fi 和蜂窝链路成批地交付 ACK；调度器会把分组扣住；两条路径之间相差几毫秒。"
        "<bookmark mark='c'/>Venkat Arun、Mohammad Alizadeh 和 Hari Balakrishnan 证明：如果这种非拥塞性的时延可以超过一个算法所收敛到的范围，那么就存在一个网络，"
        "在其中两条流之一只能得到任意小的份额。<bookmark mark='d'/>原因说起来很简单。一条流无法把自己造成的排队，和它看不到成因的时延区分开来。给一条流的路径加上一点噪声，它就会以为链路比实际更忙，于是退让。"
        "<bookmark mark='e'/>低时延、链路的充分利用，以及抖动之下的公平：三者只能选两个。",
    "We can watch it happen in our simulator. Two flows of the":
        "我们可以在模拟器里看着它发生。同一种算法的两条流共享一条二十兆比特的链路，其中一条流的 ACK 被延迟一个随机的量，最多为 D，并保持顺序，就像一条 Wi-Fi 链路可能的交付方式那样。"
        "<bookmark mark='a'/>用 Vegas，有抖动的那条流的份额稳步下降：在四十毫秒的抖动下，它只得到一点五兆比特，而另一条是十七点七，并且还在继续下降。<bookmark mark='b'/>BBR 抵抗得"
        "更好，因为它对传播时延的估计取的是最小值，能把噪声滤掉，但在四十毫秒时，分配是十五比四。<bookmark mark='c'/>Reno 受到的伤害，仅相当于任何更长的往返时间对它的伤害，而且伤害不再增长，因为它依据丢包"
        "收敛，而不是依据时延。为了这种稳健，它付出的代价，是我们在第九章看到的那整整一个缓冲区的时延。",
    "Where this leaves the field. <bookmark mark='a'/> The":
        "这个领域如今走到了哪里。<bookmark mark='a'/>定理说明了什么是不可能的，却没有给出确切的代价：当噪声可以达到 D 时，一个算法必须接受多少排队时延，才能保持在公平的某个倍数之内？那条曲线还没有人知道。"
        "<bookmark mark='b'/>一条出路是请网络帮忙。L4S 于 2023 年标准化，它让路由器远在队列积起来之前，就用显式拥塞通知，也就是 ECN，来标记分组，这样发送方就不必从时延中猜测拥塞；如果一条链路上的"
        "每个发送方都配合，队列就能保持在一毫秒以下。<bookmark mark='c'/>另一条出路是让计算机来设计规则。2013 年的 Remy 自动搜索拥塞控制规则；后来的系统用强化学习来学这些规则；而在 2021 年，A"
        "run 和同事们用 SMT 求解器，也就是第26部分的工具，证明真实算法的性质，并在其中一些里发现了缺陷。<bookmark mark='d'/>而且，还没有任何理论能描述互联网真实的样子：Reno、CUBIC、BBR，"
        "以及 QUIC 拥塞控制的十几种变体，全都共享同样的队列。<bookmark mark='e'/>这一部分的研究问题，请你在我们自己的模拟器上测量时延与公平之间的这种权衡。",
    # ------------------------------------------------------------------ s18_outro
    "What we built in this part. Reliable delivery from nothing:":
        "这一部分我们搭建了什么。从零开始的可靠交付：停等协议、交替位协议，以及窗口，还有它们恰好需要多少个序号。TCP 的握手、它的 cookie 和它的计时器。1986 年的崩溃，我们重现了它，以及 Jacobson 的解药，"
        "还有 Chiu 和 Jain 关于它公平的证明。经过测量的 Mathis 公式；队列、缓冲膨胀和 CoDel；CUBIC 和 BBR；以及 Kelly 的定理：这一切都是一个优化算法，价格标在链路上。然后是名字、跑在 Q"
        "UIC 上的网页，以及由齐普夫定律塑造的缓存。",
    "Where this comes back. Part 38 asks machines to agree over a":
        "它们会在哪里再出现。第38部分要求机器在一个会丢失和延迟消息的网络上达成一致，在那里，超时永远无法分辨一台死掉的机器和一台慢的机器。第39部分跨越这些往返来复制数据，并在许多台机器上运行作业。第42部分在 QUIC 和 "
        "TLS 之上构建浏览器。第45部分按小时租用负载均衡器和内容分发网络。而第49和第50部分，会在每一个大型服务的内部，找到重试、退避和 CoDel 的思想。",
    "In practice. On long, fast paths, make sure socket buffers":
        "在实践中。在又长又快的路径上，确保套接字缓冲区能容纳一个带宽时延积，并试试 BBR，在 Linux 上它只是一项设置。在家里，打开 fq_codel 或 CAKE，把整形速率设在略低于链路速率的地方，缓冲膨胀就会消失。复"
        "用连接：每个新连接都要花掉若干个往返和一次慢启动。要看 TCP 在做什么，带 t 和 i 选项的 ss 会显示每个连接的窗口、往返时间和重传，而 Wireshark 会画出它的序号随时间的变化。还有，要有意识地选择 DN"
        "S 的生存时间。",
    "Six problems, with full solutions in the part's notes. Pause":
        "六道习题，完整解答在这一部分的笔记里。任何一道都可以暂停来看。第五道是动手题：给我们的 TCP 加上延迟确认，就像真实的接收方那样，看看什么会坏掉。最后一道标着星号，是研究问题：当一条流的路径有噪声时，任何算法必须接受多"
        "少排队时延，才能保持公平？测量这条曲线，并把它与饥饿定理比较。",
    "Next time, Part 38: Distributed systems, agreement. Over the":
        "下一次，第38部分：分布式系统，达成一致。在这一部分这样有损的网络上，两位将军永远无法确定他们达成了一致，而没有共同的时钟，就连事件的顺序也成了一个定义问题。Fischer、Lynch 和 Paterson 证明了：当消"
        "息可以任意慢时，共识是不可能的。Paxos 和 Raft 却照样达成了共识，我们会在自己的网络上搭建 Raft，并试着把它弄坏。第38部分，达成一致。",
    "The books and papers this part follows are on screen and in":
        "这一部分所依据的书和论文都在屏幕上和笔记里。感谢观看。",
}

PHRASES = {}

import json as _json  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_watch = _Path(__file__).with_name("zh_watch.json")
if _watch.exists():  # the watch retrofit's lines (tools/zh_watch.py)
    ZH.update(_json.loads(_watch.read_text()))
