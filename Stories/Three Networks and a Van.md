---
chinese: 三张网和一辆实验车 (sān zhāng wǎng hé yí liàng shíyànchē)
aliases:
  - The Packet Radio Van
  - 从局域网到互联网
  - 三张网和一辆实验车
prerequisites:
  - "[[Networks]]"
leads_to: []
tags:
  - type/story
  - subject/computer-science
  - level/enrichment
  - domain/networks
  - era/20c
  - cast/metcalfe
  - cast/boggs
  - cast/kahn
  - cast/cerf
  - cast/strazisar
  - region/usa
---

# Three Networks and a Van 三张网和一辆实验车

> *The computer in the van was in California. So was the computer it wanted to reach. The engineers sent the data by way of London.*

## Cast of Characters

- **Robert Metcalfe and David Boggs**, at Xerox PARC, made a shared cable carry traffic between machines that were close enough to share a printer.
- **Bob Kahn**, at ARPA, needed to bring a moving radio terminal onto the network. **Vint Cerf**, at Stanford, knew what the existing ARPANET host software expected. In 1973 they began designing a way for independently built networks to carry one conversation.
- **Virginia “Ginny” Strazisar**, at Bolt Beranek and Newman (BBN), wrote early gateway software. **The packet-radio team at SRI** put a computer, a terminal and a radio into a van and took the design out on the road.

## 中文锚点

在教室里按一下“打印”，隔壁的打印机就开始吐纸了。现在把你的电脑放进一辆开动的车里，再让它把东西送到几百公里外。车一开动，墙上那根网线就够不着了。卡恩和瑟夫把改动放在两张网交接的地方：车里的无线电照常收发，远处的有线网照常传输，中间的网关负责接手。后来，一辆本来只开在加州的车，真把数据绕到伦敦，又送回了加州。

**离线试玩 · Play offline**　[互动馆目录 · Offline catalogue](../Explorables%20离线互动馆/从这里开始.html)。在互动馆目录选「三张网和一辆实验车」，跟着实验车看看数据在哪儿跨进另一张网。

## The Story

### I. Down the hall 隔壁的打印机

Start at Xerox's Palo Alto Research Center in the 1970s. A roomful of people could each have an Alto computer and still have only one good printer between them. If the machine by the window was printing, what told the next machine when it could speak? Metcalfe had studied a radio network in Hawaii where stations shared the air. With Boggs, who knew radio as well as electronics, he put a version of the idea on a coaxial cable. Everyone could listen to the cable. A station waited for quiet before it transmitted. Two stations might still start together, hear a collision, back off for independently chosen intervals and try again. The printer could stay where it was. [Computer History Museum, *The Ethernet*](https://www.computerhistory.org/revolution/networking/19/381)

Their 1976 paper reported the experimental scale: about a hundred nodes along a kilometre of cable. You could tap another nearby office into the **local area network**, or LAN. Farther away, the signal took longer to travel down the wire and back, yet a transmitter had to hear a collision before it finished sending. Physics capped how far a single shared cable could stretch. [Metcalfe and Boggs, *Ethernet: Distributed Packet Switching for Local Computer Networks*](https://www.cs.cornell.edu/courses/cs414/2001FA/papers/ethernet/ethernet.htm)

同一根电缆够得着好几个办公室，大家就能共用一台打印机。两台电脑抢在同一刻开口，也能在电缆上听出相撞，各等一小会儿再试。不过电信号来回一趟要花时间。要是把电缆一直拉到另一个城市，消息都发完了，相撞的回音还没传回来，这套办法就会失灵。

### II. A call to the other end 两座城之间

Step back to 29 October 1969. At UCLA, Charley Kline was trying to log in to a computer hundreds of miles north at Stanford Research Institute. Kline and Bill Duvall at the far end had a telephone connection as well, which was useful because somebody had to say whether the letters had arrived. **L** arrived. **O** arrived. The receiving software crashed. They fixed the problem and completed the login later that evening. The logbook entry reads “Talked to SRI Host to Host.” [UCLA, photograph of the log](https://samueli.ucla.edu/internet50-photo/) [Computer History Museum, *Internet History of the 1960s*](https://www.computerhistory.org/internethistory/1960s/)

This was the ARPANET. Each site's computer talked to a packet switch called an **Interface Message Processor**. Long-distance lines joined the switches. That made a **wide area network**, or WAN: the computer in Los Angeles could use a resource at another institution without either institution stretching a local cable across California. The ARPANET was already running before the PARC Ethernet experiment. Going from LAN to WAN solved distance, yet every site on the ARPANET still had to follow one network's rules. [Computer History Museum, *Internet History of the 1960s*](https://www.computerhistory.org/internethistory/1960s/)

SRI 那头从终端收到了 L，又收到了 O，两次都在电话里报了信。等到 G，机器崩了。连通两座城，连“程序跑崩了”这件事都得隔着几百公里互相确认。阿帕网解决了远距离的问题，可两端仍在用同一张网。假如一端在车里，只能接无线电，这个登录请求还能送出去吗？

### III. The van in the beer garden 啤酒花园里的周报

A radio terminal could move. The ARPANET's telephone line could do no such thing. At ARPA, Kahn wanted a host on a radio network to reach hosts on other networks, including the ARPANET. Requiring the radio engineers to reproduce every promise the ARPANET made indoors would be a poor start. What should they promise about a van that went into a tunnel? In 1973 Kahn asked Cerf to work on the problem. They allowed each network to keep its own internal machinery. A **gateway** at the boundary could take a packet out of one local wrapping and send it onward in a wrapping the next network understood. If data failed to arrive, the hosts at the ends could arrange recovery. [Cerf and Kahn, 1974](https://doi.org/10.1109/TCOM.1974.1092259) · [Internet Society, *A Brief History of the Internet*](https://www.internetsociety.org/internet/history-internet/brief-history-internet/)

Strazisar at BBN had to make that handoff run in software. In August 1976 the SRI team parked the van by Rossotti's beer garden, set up a terminal outside and sent their weekly progress report over the radio onto the ARPANET. Next time they would add a third network and take the terminal out on the road. [Computer History Museum, *Born in a Van*](https://computerhistory.org/blog/born-in-a-van-happy-40th-birthday-to-the-internet/) · [Strazisar Travers, oral history](https://archive.computerhistory.org/resources/access/text/2018/01/102738363-05-01-acc.pdf)

无线电网和有线网各有各的传法。工程师们把接力的本事写进网关，居然从啤酒花园把周报发了出去。这回周报跨过了两张网。下一次，车要开起来，路上还要再接一张卫星网。

### IV. To Los Angeles by way of London 去洛杉矶，绕道伦敦

![[three-networks-van.webp|640]]

*An illustrated reconstruction of SRI's packet-radio van on a Bay Area road. The equipment and antenna made the vehicle a mobile terminal.*

On 22 November 1977 an SRI van drove around the San Francisco Bay Area with a small computer and a radio on board. At the other end, a host waited at the University of Southern California's Information Sciences Institute in the Los Angeles area. The people arranging the demonstration put London on the path between them. Sending the traffic straight down California would have missed the point of the drive. [Computer History Museum, 30th-anniversary account](https://computerhistory.org/press-releases/30th-anniversary-internet-milestone/) · [SRI, *Internetworking*](https://www.sri.com/hoi/internetworking/)

Three independently built networks carried the test traffic: the Bay Area **packet radio network** (PRNET), the **ARPANET**, and the **Atlantic packet satellite network** (SATNET). Radio got traffic off the moving van. Gateways joined dissimilar networks. The host in southern California received the data after its transatlantic detour. Each kept its own way of moving packets. The gateways handled the handoffs. [Computer History Museum, *Born in a Van*](https://computerhistory.org/blog/born-in-a-van-happy-40th-birthday-to-the-internet/)

1977 年 11 月 22 日，车在旧金山湾区开，收数据的计算机在南加州。中间却特意绕到伦敦，把无线分组网、阿帕网和大西洋卫星分组网都用上了。司机在加州兜了一圈，数据过了大西洋。车在无线网里，主机在远方，三张网合力把这份数据送到了。这就是 Internet 里 **inter** 的意思。

### V. Which promise travels where? 丢了一段，谁来补？

The van ran an early **Transmission Control Program**. In the design Cerf and Kahn published in 1974, one overarching protocol covered both the passage across network boundaries and the recovery needed at the two ends. Now picture a live voice call instead of a file transfer. A file receiver needs yesterday's missing bytes. A listener in a live conversation may already have heard the next sentence by the time an old syllable can be sent again. The two jobs came apart. In the later suite, **IP** addresses and forwards datagrams on a best-effort basis. **TCP** uses acknowledgements, sequence numbers and retransmission at the hosts to deliver an ordered stream of bytes. An IP router can choose the next hop without deciding whether to ask for that syllable again. [Internet Society, *A Brief History of the Internet*](https://www.internetsociety.org/internet/history-internet/brief-history-internet/) · [RFC 791](https://www.rfc-editor.org/rfc/rfc791) · [RFC 793](https://www.rfc-editor.org/rfc/rfc793)

In 1981 Jon Postel published the **NCP/TCP Transition Plan**, naming 1 January 1983 as the deadline for ARPANET hosts to move from the old NCP to IP/TCP. The plan called for testing the new machinery while the old one was still in service. By the 1983 changeover, moving to TCP/IP was a requirement for ARPANET hosts. [RFC 801, *NCP/TCP Transition Plan*](https://www.rfc-editor.org/rfc/rfc801) · [Internet Society, historical account](https://www.internetsociety.org/internet/history-internet/brief-history-internet/)

车里跑的是早期的 TCP，当时还把两份工作放在一起。后来才拆开：IP 负责朝目的地一程一程地送；需要可靠传输时，两端的 TCP 负责发现缺口、重传、排好字节顺序。路由器看一眼目的地址，就能决定这个包下一跳走哪条路。至于整份文件齐了没有，收件的那台机器比沿途任何一台路由器都清楚。

## Cultural ripples

When a tablet on Wi-Fi sends a picture to a museum whose display uses Ethernet, the museum can replace its local cable without asking the child to replace the tablet's radio. The gateways between them can still pass the picture on.

## Connections

- **The printer and the van:** [[Networks]], Parts I and II, follows encapsulation and packet switching. [[The Internet and the Web]], Part IV, locates the router beside the local machines it serves.
- **Two kinds of question:** [[Why Seven Layers]] asks how to describe what each piece of a communications system owes to its neighbours. The OSI reference model and the running protocols aboard the van have distinct histories.

## Receipts

- Metcalfe and Boggs's [1976 Ethernet paper](https://doi.org/10.1145/360248.360253) describes the actual local cable, distributed access and working installation. The [Computer History Museum's Ethernet exhibit](https://www.computerhistory.org/revolution/networking/19/381) gives the office and radio background.
- The Computer History Museum's [1960s history](https://www.computerhistory.org/internethistory/1960s/) covers the separate UCLA–SRI login. Its [account of the van](https://computerhistory.org/blog/born-in-a-van-happy-40th-birthday-to-the-internet/) distinguishes the 1976 two-network report from the 1977 three-network test. Its [technical commemoration](https://computerhistory.org/press-releases/30th-anniversary-internet-milestone/) identifies the radio, gateway and receiving host.
- Cerf and Kahn, [*A Protocol for Packet Network Intercommunication*](https://doi.org/10.1109/TCOM.1974.1092259), May 1974. This is the proposal that preceded the eventual separation of TCP and IP. The participants' [*Brief History*](https://www.internetsociety.org/internet/history-internet/brief-history-internet/) explains why the separation mattered.
- Postel's [1981 transition plan](https://www.rfc-editor.org/rfc/rfc801) records a **scheduled operational change**. That milestone, the 1969 login and the 1977 drive answer different questions about when the Internet began.
