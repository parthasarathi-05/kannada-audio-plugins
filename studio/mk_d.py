import json,copy,sys
T=json.load(open('spec_t5.json'))
PRE="Deep blue pre-dawn darkness, soft warm glow from a small brass oil lamp, faint stars."
DAWN="First pink-orange dawn light in the sky, warm oil-lamp glow fading."
IN="Warm glow of brass oil lamps in a dim room before dawn."
def two(where): return f"Vertical medium two-shot of exactly two people, the one grandmother Ajji and the one boy Partha together {where}, both facing camera; no other person."
def sh(i,a,b,fr,ac,dl,lt,it="Story beat."):
    return dict(id=i,start_ms=a,end_ms=b,intention=it,framing=fr,action=ac,camera_movement="Slow push-in.",lighting=lt,reference_ids=["duo","partha"],dialogue=dl,transition="cut")
DOOR="at the front doorstep of an old Mandya village house with a wooden door, a raised stone thinne and a tulasi katte"
C={}
C['d1']=dict(t="Dhanurmasa Story 1 - Early Rangoli",obj="Before dawn Ajji draws a white rangoli at the doorstep with a small oil lamp beside it; sleepy Partha comes out and asks why she woke so early; she says it is Dhanurmasa and starts the story: one human year is one day for the gods; Partha is amazed.",
 sb=[sh("s_ask",0,3000,two(DOOR+", Ajji squatting over a half-drawn white dot rangoli, Partha standing in the doorway"),"Partha rubs his sleepy eyes and asks Ajji.","ಅಜ್ಜಿ, ಇನ್ನೂ ಕತ್ಲೆ! ಯಾಕಿಷ್ಟು ಬೇಗ ಎದ್ದೆ?",PRE,"Hook."),
     sh("s_ans",3000,8000,two(DOOR+", both squatting beside the white rangoli"),"Ajji smiles, pulls Partha to sit beside her and keeps drawing white rangoli lines from her fingers.","ಇದು ಧನುರ್ಮಾಸ ಕಂದ. ಬಾ, ರಂಗೋಲಿ ಹಾಕ್ತಾ ಕಥೆ ಹೇಳ್ತೀನಿ.",PRE),
     sh("s_year",8000,12500,two(DOOR+", sitting together beside the rangoli"),"Ajji raises one finger and speaks with a twinkle while Partha listens closely.","ನಮ್ಗೆ ಒಂದು ವರ್ಷ ಅಂದ್ರೆ, ದೇವ್ರಿಗೆ ಒಂದೇ ದಿನ ಗೊತ್ತಾ?",PRE),
     sh("s_wow",12500,15000,two(DOOR+", sitting together"),"Partha's eyes go wide and he asks.","ಹೌದಾ ಅಜ್ಜಿ? ಹೆಂಗೆ?",PRE)],
 vd="Warm grandmother and bright five-year-old boy. Ajji, innu katle, yaakishtu bega edde; idu dhanurmaasa kanda, baa rangoli haakta kathe heliteeni; namge ondu varsha andre devrige onde dina gottaa; houdaa ajji, henge: clear.")
C['d2']=dict(t="Dhanurmasa Story 2 - Gods Dawn and Andal",obj="At the small home puja corner Ajji lights the lamp with Partha beside her and explains that Dhanurmasa is the early-morning time of the gods, so we worship before sunrise; she tells of Andal, a girl who sang to Lord Ranganatha every morning this month, and Ranganatha married her; Partha is delighted.",
 sb=[sh("s_dawn",0,6000,two("sitting together on the floor before a small home puja shelf with a brass oil lamp and a framed picture of reclining Lord Vishnu"),"Ajji lights the brass lamp with a matchstick and folds her hands; Partha folds his hands too, well away from the flame.","ಈ ಧನುರ್ಮಾಸ ದೇವ್ರಿಗೆ ಬೆಳಗಿನ ಜಾವ. ಅದಕ್ಕೆ ನಾವೂ ಸೂರ್ಯ ಹುಟ್ಟೋಕೆ ಮುಂಚೆ ಪೂಜೆ ಮಾಡ್ತೀವಿ.",IN),
     sh("s_andal",6000,12500,two("sitting together before the glowing home puja shelf"),"Ajji turns to Partha and tells the story softly with gentle hand movements; Partha hugs his knees and listens, smiling.","ಹಿಂದೆ ಆಂಡಾಳ್ ಅನ್ನೋ ಹುಡುಗಿ ಈ ತಿಂಗ್ಳು ದಿನಾ ಬೆಳಗ್ಗೆ ರಂಗನಾಥನಿಗೆ ಹಾಡು ಹೇಳ್ತಿದ್ಲು. ಕೊನೆಗೆ ರಂಗನಾಥನೇ ಅವಳನ್ನ ಮದುವೆ ಆದ!",IN),
     sh("s_joy",12500,15000,two("sitting together before the puja shelf"),"Partha claps his hands softly and speaks.","ಅಬ್ಬಾ! ಎಷ್ಟು ಚೆನ್ನಾಗಿದೆ ಅಜ್ಜಿ!",IN,"Reaction.")],
 vd="Warm grandmother storytelling voice, gentle. Ee dhanurmaasa devrige belagina jaava, adakke naavu soorya huttoke munche pooje maadteevi; hinde Aandaal anno hudugi...; abbaa, eshtu chennaagide ajji: clear.")
C['d3']=dict(t="Dhanurmasa Story 3 - Srirangapatna and CTA",obj="At dawn Ajji and Partha stand beside the finished rangoli with the lamp; Ajji says Vaikuntha Ekadashi is celebrated grandly at the Ranganatha temple in our Srirangapatna; Partha says he will come too, then asks viewers to like, share and subscribe if they liked Ajji's story; both wave.",
 sb=[sh("s_srp",0,5500,two(DOOR+", standing beside a finished white rangoli with a small lit oil lamp in its centre"),"Ajji puts an arm around Partha and points far away towards the river side while speaking.","ನಮ್ ಶ್ರೀರಂಗಪಟ್ಟಣದ ರಂಗನಾಥನ ಗುಡೀಲೂ ವೈಕುಂಠ ಏಕಾದಶಿ ತುಂಬಾ ಜೋರಾಗಿ ಆಗುತ್ತೆ.",DAWN),
     sh("s_come",5500,8500,two(DOOR+", standing together beside the rangoli"),"Partha jumps a little with excitement and speaks; Ajji laughs and nods.","ಹಂಗಾದ್ರೆ ನಾನೂ ಬರ್ತೀನಿ ಅಜ್ಜಿ!",DAWN),
     sh("s_cta",8500,15000,two(DOOR+", standing together, Partha in front with a big smile"),"Partha gives a thumbs up and speaks to camera; then both wave.","ಅಜ್ಜಿ ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",DAWN,"Call to action.")],
 vd="Warm grandmother and bright five-year-old boy. Nam Shrirangapattanada Ranganaathana gudeelu vaikuntha ekaadashi tumbaa joraagi aagutte; hangaadre naanu barteeni ajji; ajji kathe ishta aadre like, share, subscribe maadi: clear.")

BED="Dark village bedroom before dawn, lit only by one small brass oil lamp, warm glow."
C['d0']=dict(t="Dhanurmasa Story 0 - Wake Up Hook",obj="Hook: in the dark a small oil lamp is lit; Ajji gently wakes sleeping Partha saying Dhanurmasa has started; he yawns that it is still dark; Ajji says one morning puja this month gives merit equal to a thousand years of puja; Partha jumps up wide awake.",
 sb=[dict(id="lamp",start_ms=0,end_ms=1500,intention="Hook visual.",framing="Vertical extreme close-up of a small brass oil lamp in total darkness as its wick catches flame; no people.",action="The wick lights and a warm golden flame blooms in the dark.",camera_movement="Locked-off.",lighting=BED,reference_ids=[],dialogue="",transition="cut"),
     sh("s_wake",1500,5000,two("in a dark village bedroom, Partha lying asleep on a floor mattress under a thin cotton blanket up to his waist, Ajji kneeling beside him with the lit lamp"),"Ajji gently strokes Partha's hair and wakes him.","ಪಾರ್ಥಾ, ಏಳು ಕಂದ! ಧನುರ್ಮಾಸ ಶುರುವಾಯ್ತು!",BED,"Wake-up."),
     sh("s_yawn",5000,7500,two("in the dark bedroom, Partha sitting up on the mattress, Ajji kneeling beside him"),"Partha sits up, yawns and rubs his eyes, then speaks sleepily.","ಅಜ್ಜಿ... ಇನ್ನೂ ಕತ್ಲೆ ಅಲ್ವಾ?",BED),
     sh("s_hook",7500,12500,two("in the dark bedroom, close together on the mattress, lamp glowing between them"),"Ajji leans in with wide excited eyes and holds up one finger as she tells him.","ಈ ತಿಂಗ್ಳು ಬೆಳಗ್ಗೆ ಒಂದು ದಿನ ಪೂಜೆ ಮಾಡಿದ್ರೆ, ಸಾವಿರ ವರ್ಷ ಪೂಜೆ ಮಾಡಿದಷ್ಟು ಪುಣ್ಯ!",BED,"The surprising claim."),
     sh("s_up",12500,15000,two("in the dark bedroom"),"Partha throws off the blanket, jumps to his feet wide awake and speaks; Ajji laughs.","ಸಾವಿರ ವರ್ಷನಾ?! ಎದ್ದೆ ಅಜ್ಜಿ!",BED,"Payoff.")],
 vd="Warm grandmother and bright five-year-old boy. Paarthaa, elu kanda, dhanurmaasa shuruvaaytu; ajji innu katle alvaa (sleepy); ee tinglu belagge ondu dina pooje maadidre, saavira varsha pooje maadidashtu punya; saavira varshanaa, edde ajji: clear.")
C['d4']=dict(t="Dhanurmasa Story 4 - More About the Month",obj="At first light on the doorstep beside the finished rangoli, Partha asks why it is called Dhanurmasa; Ajji explains the Sun enters Dhanu rashi, from 16 December to Sankranti; Andal's thirty songs are the Tiruppavai, still sung in Vishnu temples every morning; no weddings or housewarmings this month; Partha asks what Vaikuntha Ekadashi is and Ajji says the Vaikuntha door is opened in Vishnu temples that day.",
 sb=[sh("s_q1",0,3000,two(DOOR+", sitting together on the stone thinne beside a finished white rangoli"),"Partha tilts his head and asks curiously.","ಧನುರ್ಮಾಸ ಅಂತ ಯಾಕೆ ಹೆಸ್ರು ಅಜ್ಜಿ?",DAWN,"Question."),
     sh("s_sun",3000,9000,two(DOOR+", sitting together on the thinne"),"Ajji points up at the brightening eastern sky while explaining; Partha looks up.","ಸೂರ್ಯ ಧನು ರಾಶಿಗೆ ಬರೋ ತಿಂಗ್ಳು. ಡಿಸೆಂಬರ್ ಹದಿನಾರರಿಂದ ಸಂಕ್ರಾಂತಿ ತನಕ ಇರುತ್ತೆ.",DAWN,"Fact."),
     sh("s_song",9000,15000,two(DOOR+", sitting together on the thinne"),"Ajji sways gently as if humming a song; Partha sways along, smiling.","ಆಂಡಾಳ್ ಹಾಡಿದ ಮೂವತ್ತು ಹಾಡೇ ತಿರುಪ್ಪಾವೈ. ಈಗ್ಲೂ ವಿಷ್ಣು ಗುಡೀಲಿ ದಿನಾ ಬೆಳಗ್ಗೆ ಹಾಡ್ತಾರೆ.",DAWN,"Fact."),
     sh("s_rule",15000,19000,two(DOOR+", sitting together on the thinne"),"Ajji shakes her head gently and then folds her hands while speaking; Partha listens.","ಈ ತಿಂಗ್ಳು ಮದುವೆ, ಗೃಹಪ್ರವೇಶ ಮಾಡಲ್ಲ. ಬರೀ ದೇವ್ರ ಪೂಜೆ.",DAWN,"Fact."),
     sh("s_q2",19000,21500,two(DOOR+", sitting together on the thinne"),"Partha raises his hand like in class and asks.","ವೈಕುಂಠ ಏಕಾದಶಿ ಅಂದ್ರೆ ಏನಜ್ಜಿ?",DAWN,"Question."),
     sh("s_door",21500,26000,two(DOOR+", sitting together on the thinne"),"Ajji spreads both hands wide like a big door opening; Partha's eyes go wide.","ಅವತ್ತು ವಿಷ್ಣು ಗುಡೀಲಿ ವೈಕುಂಠ ಬಾಗ್ಲು ತೆಗೀತಾರೆ. ಅದ್ರಲ್ಲಿ ಹೋದ್ರೆ ಪುಣ್ಯ ಅಂತಾರೆ.",DAWN,"Fact.")],
 vd="Warm grandmother and bright five-year-old boy. Dhanurmaasa anta yaake hesru; soorya dhanu raashige baro tinglu, december hadinaararinda sankraanti tanaka; Aandaal haadida moovattu haade Tiruppaavai; vaikuntha ekaadashi andre enajji; vaikuntha baaglu: clear.")
k=sys.argv[1];c=C[k];s=copy.deepcopy(T)
s['blueprint']['selection_reason']="Animated grandmother-grandson storytelling scene with on-camera Kannada dialogue; no named template fits."
s['brief']['objective']=c['obj'];s['storyboard']=c['sb'];s['output']['duration_seconds']=c['sb'][-1]['end_ms']//1000
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha in their Mandya village home during Dhanurmasa; Ajji tells the meaning of the month."
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='d3' else "none"
s['visual_direction']['concept']="A cosy pre-dawn Dhanurmasa morning: grandmother and grandson draw rangoli and light the lamp together while she tells why this month is special; darkness turns to dawn by the end."
s['visual_direction']['setting']="Old village house near Malavalli, Mandya: front doorstep with red-oxide floor, wooden door, stone thinne, tulasi katte, white rangoli; inside a small home puja shelf with brass oil lamps and a framed picture of reclining Lord Vishnu."
s['visual_direction']['continuity']="Exactly one Ajji and exactly one Partha, together in every shot, never duplicated, no third person. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."
s['audio']['voice_direction']=("Same voices. Slow, very clear everyday Mandya Kannada; full vowels. "+c['vd'])[:300]
s['audio']['ambience']="Quiet pre-dawn village: crickets, a distant rooster, soft temple bell far away." if k!='d4' else "Quiet dawn village: birds waking, a distant rooster, soft temple bell far away."
s['audio']['music']="Light original South Indian instrumental, soft flute and gentle veena, slow, always under the voices."
s['constraints']=["Exactly one Ajji and exactly one Partha appear together in every shot; never a duplicate of either, no other people, no flashback characters.",
 "Partha never touches the lamp flame or matchstick.",
 "Speech must be the exact Kannada lines, clear and conversational; the character named in the action as speaking is the one talking.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere, including in the rangoli and the picture frame.",
 "Each spoken line is spoken entirely within its own shot.",
 "No food anywhere in the frame."]
if k=='d0': s['constraints'].append('Partha sleeps fully dressed in his LIGHT BLUE half-sleeve shirt and navy shorts.')
s['reference_images']=[r for r in s['reference_images'] if r['id'] in ('duo','partha')]
s['assumptions']=["The Andal story and the gods'-day meaning of Dhanurmasa are retold simply from traditional sources; visuals are original."]
for x in s['storyboard']:
    assert len(x['framing'])<=350,(x['id'],len(x['framing']))
    w=len(x['dialogue'].split());d=(x['end_ms']-x['start_ms'])/1000
    assert w<=3*d,(x['id'],w,d)
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=False)
print(k,'ok')
