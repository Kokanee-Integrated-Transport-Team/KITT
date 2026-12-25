 // every wire
 const ln=(d,c,w=3)=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none"/>`,dev=(y,h,t,sub,f='#fff',st='#6c6d6f',tc='#3f4043')=>`<rect x="16" y="${y}" width="148" height="${h}" rx="4" fill="${f}" stroke="${st}" stroke-width="1.5"/><text x="90" y="${y+h/2-3}" text-anchor="middle" font-size="13.5" font-weight="600" fill="${tc}">${t}</text><text x="90" y="${y+h/2+13}" text-anchor="middle" font-size="12" fill="${tc}">${sub}</text>`;
 const pin=(y,t,on)=>`<rect x="498" y="${y-8.5}" width="136" height="17" rx="3" fill="${on?'#0000dd':'#ececf0'}"/><text x="566" y="${y+4.2}" text-anchor="middle" font-size="12" font-weight="600" fill="${on?'#fff':'#3f4043'}">${t}</text>`;
 let m=`<rect x="488" y="38" width="156" height="264" rx="5" fill="#fff" stroke="#6c6d6f" stroke-width="1.5"/>`;
 const row=(y,c,t,p,on)=>{m+=ln(`M164 ${y}H498`,c)+`<rect x="${326-t.length*3-5}" y="${y-8}" width="${t.length*6+10}" height="16" fill="#f7f7f9"/><text x="326" y="${y+4.2}" text-anchor="middle" font-size="12.5" fill="#3f4043">${t}</text>`+pin(y,p,on)};
 row(50,'#ff3040','red: only during a move','+5 V, by pin D6',0);row(70,'#ff9a1f','orange: which way to turn','D9',1);row(90,'#6b4426','brown: ground','0 V',0);
 row(118,'#ff3040','supply for the switches','+5 V',0);row(138,'#2f6bff','A: rails set for the main','D30',1);row(158,'#19a45a','B: rails set for the siding','D31',1);row(178,'#9aa0ae','X: position proven','D28',1);
 row(206,'#ff3040','from the red rail','frog relays',0);row(226,'#2b2c30','from the black rail','frog relays',0);row(246,'#ff8a1f','to the frog','relays, by pin D8',0);
 row(272,'#9aa0ae','light senders','D10, D25 to D27',1);row(291,'#9aa0ae','light receivers','D34 to D36',1);
 m+=dev(42,56,'servo','its own 3-wire lead','#34363c','#22242a','#fff')+dev(110,76,'2 switches','4 x 0.20 mm² (24 AWG)')+dev(198,56,'track and frog','3 x 0.82 mm² (18 AWG)','#fff4e8','#ff8a1f')+dev(262,39,'3 light beams','0.20 mm² (24 AWG)');svg('o1',658,310,m);
