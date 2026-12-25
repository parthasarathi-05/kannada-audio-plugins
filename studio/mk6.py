import json,copy,sys
base=json.load(open('spec_c1.json'))
FR="Vertical medium two-shot: Ajji on the LEFT and the single boy Partha on the RIGHT, sitting together on a woven mat at the home puja corner; only these two people, nobody else."
LIGHT="Warm glow of brass oil lamps on the puja shelf behind them at dusk, far from Partha."
def A(i,s,e,act,d): return dict(id=i,start_ms=s,end_ms=e,intention="Ajji tells the story.",framing=FR,action="Ajji, the grandmother with bare eyes and no glasses, "+act+" and speaks in her low elderly storytelling voice; Partha listens silently.",camera_movement="Slow push-in.",lighting=LIGHT,reference_ids=["duo","partha"],dialogue=d,transition="cut")
def P(i,s,e,act,d,intent="Partha reacts."): return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=FR,action="Partha, the little boy, "+act+" and speaks in his small child voice; Ajji is silent.",camera_movement="Slow push-in.",lighting=LIGHT,reference_ids=["duo","partha"],dialogue=d,transition="cut")
def B(i,s,e,fr,act,light): return dict(id=i,start_ms=s,end_ms=e,intention="Storybook flashback.",framing=fr,action=act,camera_movement="Slow push-in.",lighting=light,reference_ids=[],dialogue="",transition="cut")
C={
'r6a':dict(title="Rayara Kathe 6 A - The Guru's Wish",obj="Start of a 30-second Thursday story reel (Rayara Kathe part 6): Partha says today is Thursday and asks for Rayaru's story; Ajji says Rayaru's first name was Venkatanatha and his guru was Sudhindra Tirtha; flashback of an old matha courtyard with palm-leaf manuscripts; Ajji says the guru wished Venkatanatha would become the next swamiji.",
 sb=[P("ask",0,3000,"claps his hands eagerly","ಅಜ್ಜಿ, ಇವತ್ತು ಗುರುವಾರ! ರಾಯರ ಕಥೆ ಹೇಳಿ!",intent="Hook."),
     A("name",3000,8500,"smiles and begins the story with an open hand","ರಾಯರ ಮೊದಲ ಹೆಸರು ವೆಂಕಟನಾಥ. ಅವರ ಗುರುಗಳು ಸುಧೀಂದ್ರ ತೀರ್ಥರು."),
     B("matha",8500,11000,"Vertical close-up of old palm-leaf manuscripts tied with thread on a low wooden reading stand in the stone courtyard of an old South Indian matha, a brass lamp and tulasi nearby; no people.","A gentle breeze lifts the top palm leaf; a jasmine petal falls.","Soft golden storybook light with gentle haze."),
     A("wish",11000,15000,"nods gently, hand on her chest","ವೆಂಕಟನಾಥನೇ ಮುಂದಿನ ಸ್ವಾಮಿಗಳು ಆಗ್ಬೇಕು ಅಂತ ಗುರುಗಳ ಆಸೆ.")],
 vd="Guruvaara, Venkatanaatha, Sudheendra Theertharu, mundina swaamigalu clear."),
'r6b':dict(title="Rayara Kathe 6 B - Raghavendra Tirtha",obj="End of a 30-second Thursday story reel (part 6): Partha asks if he agreed; Ajji says at first he did not, then Saraswati Devi came in his dream and told him to accept; flashback of a folded saffron cloth and a wooden danda in golden light; Ajji says that is how he became Raghavendra Tirtha; Partha says if you liked the story, like, share and subscribe.",
 sb=[P("q",0,2500,"tilts his head curiously","ಅವರು ಒಪ್ಪಿಕೊಂಡ್ರಾ?"),
     A("dream",2500,7500,"raises a finger and smiles softly","ಮೊದಲು ಒಪ್ಪಲಿಲ್ಲ. ಆಮೇಲೆ ಕನಸಲ್ಲಿ ಸರಸ್ವತಿ ದೇವಿ ಬಂದು, ಒಪ್ಪಿಕೋ ಅಂದ್ರಂತೆ."),
     B("kavi",7500,9500,"Vertical close-up of a neatly folded saffron cloth and a plain wooden danda staff resting on a low wooden stand beside a brass kamandala, inside an old stone matha hall; no people, no hands, no faces.","Golden light slowly brightens over the saffron cloth.","Soft golden storybook light with gentle haze."),
     A("name",9500,12000,"joins her palms reverently","ಹಾಗೆ ಅವರು ರಾಘವೇಂದ್ರ ತೀರ್ಥರಾದ್ರು."),
     P("cta",12000,15000,"gives a big thumbs-up to the camera","ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",intent="Call to action.")],
 vd="Oppikondraa, kanasalli Saraswati Devi, Raaghavendra Theertharaadru, like share subscribe clear."),
}
k=sys.argv[1]; c=C[k]; d=copy.deepcopy(base); s=d.get('production_spec',d)
s['brief']['objective']=c['obj']+" "+c['title']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha at the home puja corner telling a devotional story of Sri Raghavendra Swamy; flashbacks show only places and objects."
s['brief']['verified_claims']=["Devotional tradition: Venkatanatha's guru Sudhindra Tirtha wished him to succeed; after a dream of Goddess Saraswati he accepted sanyasa (1621, Thanjavur) and became Raghavendra Tirtha."]
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='r6b' else "none"
s['brief']['audience']="Kannada-speaking devotional families from Mandya and Mysuru on Instagram and YouTube."
s['visual_direction']['concept']="Thursday evening story time at the puja corner, with gentle storybook flashbacks."
s['visual_direction']['setting']="Home puja corner of an old village house near Malavalli, Mandya: lit brass oil lamps on a high shelf behind them, marigold and jasmine, a small plain silver Brindavana-shaped model (no pictures, no idols, no writing); red-oxide floor, woven mat, dusk window."
s['visual_direction']['look']="Soft rounded 3D animated storybook style matching the reference; warm lamp glow; flashbacks with soft golden haze; vertical 9:16, bottom fifth kept simple for titles."
s['visual_direction']['continuity']="Exactly one Ajji (left) and exactly one Partha (right), sitting together on the mat in every present-day shot, never duplicated, no third person; the lamps stay on the high shelf behind them, far from Partha. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes with NO glasses. Partha: LIGHT BLUE half-sleeve shirt, navy shorts. Flashbacks contain no people."
s['storyboard']=c['sb']
s['audio']['voice_direction']=("Two voices: Ajji is a 70-year-old grandmother, low warm storytelling voice; Partha is a 5-year-old boy, high bright voice. Slow, very clear everyday Mandya Kannada. "+c['vd'])[:300]
s['audio']['music']="Gentle original devotional-feel instrumental, soft flute and veena, kept low under the speech; no singing."
s['audio']['ambience']="Evening crickets; soft temple-bell feel in flashbacks."
s['constraints']=["Ajji NEVER wears glasses or spectacles; her eyes are always bare.",
 "Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji. No other people.",
 "Rayaru the saint is never shown; no deities, goddesses, idols or pictures of deities anywhere.",
 "Flashbacks show only places and objects, never any person, face or hand.",
 "Partha never touches or goes near the lamps or any flame.",
 "Each line is spoken only by the character the action names, in that character's own voice: grandmother low and elderly, boy high and childlike.",
 "Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere.","No food anywhere in the frame."]
s['assumptions']=["Story follows the popular devotional tradition; flashbacks are artistic storybook depictions."]
for b in s['storyboard']:
    w=len(b['dialogue'].split()); dur=(b['end_ms']-b['start_ms'])/1000; assert w<=3*dur,(b['id'],w,dur); assert len(b['framing'])<=350 and len(b['action'])<=600
assert len(s['audio']['voice_direction'])<=300
json.dump(dict(title=c['title'],spec=s),open(f'spec_{k}.json','w'),ensure_ascii=True)
print(k,'ok')
