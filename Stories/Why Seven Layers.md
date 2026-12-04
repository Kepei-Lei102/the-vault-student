---
chinese: 为什么偏偏是七层 (wèishénme piānpiān shì qī céng)
aliases:
  - 为什么偏偏是七层
prerequisites:
  - "[[Networks]]"
leads_to: []
tags:
  - type/story
  - subject/computer-science
  - domain/networks
  - level/enrichment
  - era/20c
  - cast/bachman
  - cast/zimmermann
---

# Why Seven Layers 为什么偏偏是七层

> The meeting had produced four working groups. Hubert Zimmermann wanted something he could take home on paper.

## Cast of Characters

- **Charles Bachman**, a database designer at Honeywell and chair of ISO’s new Open Systems Interconnection subcommittee. Years of database work had focused him on the minimum two independent systems must agree on.
- **Hubert Zimmermann**, a French engineer from the CYCLADES networking project, led the architecture working group. His 1980 paper sets out the reasoning behind the seven layers. A later oral history records what it took to get the first few pages written.

## 中文锚点

寄包裹时，你把杯子裹好，快递员在箱子上贴单，转运站再把一批箱子装车。杯子裹了几层纸，跟路上要经几拨人手，是两码事。1978 年，齐默尔曼和同事们要解的，正是怎么分工交接的难题。做电缆的、造计算机的、写文件传输程序的人都在场，他们得先划清界线：哪一段各管各的，交接处又必须把什么谈拢。会快开完了，齐默尔曼坚持先把达成的共识写在纸上。那天留下的七层，今天还帮人分辨一个毛病该找谁修。

**离线试玩 · Play offline**　[互动馆目录 · Offline catalogue](../Explorables%20离线互动馆/从这里开始.html)。在互动馆目录选「为什么偏偏是七层」，动手拆开一幅画经过各层时加上的封装。

## The Story

### Act I — One customer's purchasing problem / 一个买家的难题

Imagine buying the machines for a car factory. The company that makes your computer would be delighted to sell you all the other computers too. Your suppliers have already bought theirs. An incompatible machine is a tolerable inconvenience for the vendor that sold it and an expensive nuisance for the customer who has to get a parts order across the boundary. General Motors was among the companies that saw a reason to care about open systems. [Andrew L. Russell, *OSI: The Internet That Wasn’t*](https://spectrum.ieee.org/osi-the-internet-that-wasnt)

In 1977 ISO set up a subcommittee on Open Systems Interconnection and chose database designer Charles Bachman to chair it. Years of database work had trained him to think in terms of **interfaces**. Two teams could build quite different things if each knew what the other side of their boundary promised. Asking every manufacturer to agree on the insides of every machine would give them considerably more to fight about. [Bachman’s recollections, *The History of Computer Communications*, §8.12](https://historyofcomputercommunications.info/section/8.12/Open-System-Interconnection-%28OSI%29-1975-1979/)

中文：从电脑厂商的立场看，让整座工厂都买自家的设备最省事。可对汽车厂来说，订零件时总得把订单发进零件供应商的电脑。数据库设计师巴赫曼带来一个办法：先约定两边交接时各能得到什么，把内部怎么造留给各家自己决定。

### Act II — Keep the paper / 散会前留下什么

At the first plenary in Washington in early 1978, the national contributions already had an important thing in common. They divided the problem into layers. The delegates organised four working groups, including one for architecture. Bachman was ready to call it a day. Zimmermann wanted people to put their agreements in writing before everyone dispersed. Bachman thought it premature, but let them try. Zimmermann later remembered a small group staying on that evening to cut, paste and write. He estimated the result at twelve pages. [Participants’ oral histories, §8.12](https://historyofcomputercommunications.info/section/8.12/Open-System-Interconnection-%28OSI%29-1975-1979/)

![[why-seven-layers.webp|680]]
*An imagined editorial print of the drafting work. The people, paper strips and room are an illustration of the recollection.*

The competing sketches had five, six or seven layers. In Zimmermann’s recollection the seven-part arrangement came from the US contribution. His recollection was that it was “not worse than the others,” and the other contributions would fit inside it. That evening produced a working draft. Years of work still lay between those pages and the published ISO 7498 basic reference model. [Oral history](https://historyofcomputercommunications.info/section/8.12/Open-System-Interconnection-%28OSI%29-1975-1979/) · [Original standard, ISO 7498:1984](https://www.iso.org/standard/14252.html)

中文：大家都赞成分层，只是分几层没谈拢：有人提五层，有人提六层。齐默尔曼后来回忆，美方的七层方案装得下别家的想法。散会后几个人留下来剪剪贴贴，先拼出十来页能接着改的初稿。正式标准还得再等好几年。

### Act III — Try moving a line / 试着挪一条线

Why keep their boundaries? In his 1980 account Zimmermann gave a practical test. Put similar functions together. Draw a boundary where relatively little information has to pass through it. Give a function its own layer when it needs a different abstraction. Keep the total small enough for people to work with. Those aims pull in different directions, and seven was a workable compromise between them. [Zimmermann, 1980, §VI-A, p. 429](https://www.cs.cmu.edu/~srini/15-744/S01/readings/Zim80.pdf)

Try joining the network and transport jobs. A gateway at the edge of two networks needs to know where to send a packet next. A receiving program may need to know whether bytes are missing from the middle of a long file. Only the ends can judge what arrived across the whole journey. The gateway can pass each packet on. The receiving host keeps track of the gaps. Now split everything as finely as you can. Soon each team spends its day specifying what to say to the team at the next desk. A boundary costs something too.

中文：网关收到一个包，手头就能查出下一跳。整份文件缺了哪一段，收件端才有材料核对。分开以后，网关转完这个包就能接着干活。可如果每件小事都单列一层，两组人又得为每一次交接单写一份规矩。

### Act IV — Unpack one drawing / 拆开一幅画

Take an ordinary drawing sent over TCP/IP. In the seven-layer vocabulary, **application (7)** covers the network service the program uses. **Presentation (6)** handles how information is represented, so the other side can interpret it. **Session (5)** covers managing a dialogue, including synchronisation where needed. The deployed Internet suite usually groups such work with the application. A drawing encoded as a PNG already has a representation before a single packet leaves the desk.

中文：寄的是什么文件，是应用层（7）关心的事；两边按什么格式解释数据，归表示层（6）；一次对话怎么接续、需要时从哪里恢复，是会话层（5）的事。日常应用往往把这几份工作一起做掉。

**Transport (4)** covers communication between endpoints. TCP puts a header on a segment, numbers the bytes and can retransmit missing data. **Network (3)** gets packets across networks. An IP header carries the destination a router uses. **Data link (2)** carries the packet on a particular link. On Ethernet that means a frame, with a header and a trailer. **Physical (1)** turns the transmission into signals. At a routed boundary the incoming link frame ends, and the outgoing link carries the IP packet in a fresh frame. Only at the destination does the receiving host’s software reassemble an ordered stream for the program.

中文：把“套娃”画准，可以从一小段图片数据往外包：传输层（4）的 TCP 分段、网络层（3）的 IP 数据包、数据链路层（2）的以太网帧。到了下一台路由器，本跳的帧完成任务，下一跳要重新封装。物理层（1）把帧里的比特变成线上传送的信号。抓取这个以太网帧，能看到链路、IP 和 TCP 各自留下的首部。七层图上其余那些工作，也各有去处。[ITU-T X.200, §§6–7](https://www.itu.int/rec/T-REC-X.200-199407-I/en) · [Internet architecture, RFC 1122 §1.1.3](https://www.rfc-editor.org/rfc/rfc1122#section-1.1.3)

## Cultural ripples

When the picture fails to load, an engineer can start at the cable. Is there a signal? Can a frame reach the neighbour? Is there a route to the remote network? Did the receiving application understand the file? Each question gives a different person something concrete to test. The working Internet followed the TCP/IP family in [[Three Networks and a Van]]. Zimmermann’s group left a vocabulary useful even to people building with another stack.

## Connections

- [[Networks]] follows a message down the Internet protocol stack and counts the bytes added along the way.
- [[The Internet and the Web]] follows the addresses and gateways that get a packet off the local link.
- [[Three Networks and a Van]] follows the experimenters who put dissimilar networks in the same journey.

## Receipts

- [The History of Computer Communications, §8.12](https://historyofcomputercommunications.info/section/8.12/Open-System-Interconnection-%28OSI%29-1975-1979/) preserves the meeting participants’ recollections, including the competing layer counts and the estimate of the draft’s length.
- [Hubert Zimmermann, *OSI Reference Model*, IEEE Transactions on Communications, April 1980, pp. 425–432](https://www.cs.cmu.edu/~srini/15-744/S01/readings/Zim80.pdf). The architect’s near-contemporary explanation of layer selection and the staged standardisation work.
- [Andrew L. Russell, *OSI: The Internet That Wasn’t*](https://spectrum.ieee.org/osi-the-internet-that-wasnt) reconstructs the customer, manufacturer and telecommunications interests around the standard.
- [ITU-T X.200](https://www.itu.int/rec/T-REC-X.200-199407-I/en) gives the revised basic reference model. [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122) describes Internet host layering.
