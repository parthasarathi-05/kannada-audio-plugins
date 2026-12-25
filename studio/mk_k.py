import json,copy,sys
T=json.load(open('spec_rD.json'))
W="Warm Sunday-morning window light and firelight."
def two(where): return f"Vertical medium two-shot: Ajji on the LEFT and the single boy Partha on the RIGHT, together {where}; only these two people, nobody else."
def sh(i,a,b,fr,ac,dl,refs=["duo","partha"],it="Step."):
    return dict(id=i,start_ms=a,end_ms=b,intention=it,framing=fr,action=ac,camera_movement="Slow push-in.",lighting=W,reference_ids=refs,dialogue=dl,transition="cut")
def br(i,a,b,fr,ac,refs=[]): return sh(i,a,b,fr+"; no people.",ac,"",refs,"Food close-up.")
STOVE="in the village kitchen, Ajji at the firewood stove at the far left edge, Partha by the window two steps away from the fire"
MAT="sitting on a woven floor mat in the village kitchen"
CH="cleaned country-chicken curry-cut pieces (lean, with skin off)"
SAARU="a thin, spicy, reddish-brown country-chicken curry with chicken pieces"
C={}
C['k1']=dict(t="Naati Koli Saaru 1 - Sunday Baadoota",spk="Partha shots 1 and 3; Ajji shots 2 and 4",
 obj="Sunday morning: Partha asks what the Sunday feast is; Ajji says country chicken curry with hot ragi mudde; Partha wants to help and Ajji gives him garlic to peel.",
 sb=[sh("q",0,3500,two(MAT),"Partha, the little boy, bounces excitedly and asks in his small child voice; Ajji is silent.","ಅಜ್ಜಿ, ಇವತ್ತು ಭಾನುವಾರ! ಬಾಡೂಟ ಏನು?",it="Hook question."),
     sh("a",3500,7500,two(MAT),"Ajji, the grandmother, smiles widely and answers in her low elderly voice; Partha listens.","ನಾಟಿ ಕೋಳಿ ಸಾರು, ಬಿಸಿ ಬಿಸಿ ಮುದ್ದೆ!"),
     sh("p",7500,10500,two(MAT),"Partha claps his hands and speaks in his small child voice; Ajji is silent.","ಹೈ! ನಾನೂ ಸಹಾಯ ಮಾಡ್ತೀನಿ!"),
     sh("g",10500,15000,two(MAT),"Ajji hands Partha a small steel plate of whole garlic bulbs and speaks in her low elderly voice; Partha starts peeling a garlic clove.","ಸರಿ ಮರಿ, ಬೆಳ್ಳುಳ್ಳಿ ಸಿಪ್ಪೆ ಬಿಡ್ಸು.")])
C['k2']=dict(t="Naati Koli Saaru 2 - Wash with Turmeric",spk="Ajji shots 2 and 4; Partha shot 3",
 obj="Ajji washes the country chicken with turmeric and salt; Partha asks why turmeric; Ajji explains it removes the smell and cleans it.",
 sb=[br("bowl",0,2500,"Vertical close-up of a big steel bowl of "+CH+" sprinkled with bright yellow turmeric powder and salt","Water is poured into the bowl and the turmeric swirls."),
     sh("wash",2500,7500,two("at a stone washing slab in the sunny open backyard, no stove or fire anywhere"),"Ajji rubs turmeric and salt into the chicken pieces in the steel bowl and rinses them; Partha watches with his hands behind his back; Ajji speaks in her low elderly voice.","ನಾಟಿ ಕೋಳಿನ ಅರಿಶಿನ, ಉಪ್ಪು ಹಾಕಿ ಚೆನ್ನಾಗಿ ತೊಳೀಬೇಕು."),
     sh("why",7500,10000,two("at a stone washing slab in the sunny open backyard, no stove or fire anywhere"),"Partha tilts his head and asks in his small child voice; Ajji is silent.","ಯಾಕಜ್ಜಿ ಅರಿಶಿನ?"),
     sh("ans",10000,15000,two("at a stone washing slab in the sunny open backyard, no stove or fire anywhere"),"Ajji smiles at Partha and explains in her low elderly voice; Partha nods.","ವಾಸನೆ ಹೋಗುತ್ತೆ, ಕೋಳಿ ಚೊಕ್ಕ ಆಗುತ್ತೆ ಮರಿ.")])
C['k3']=dict(t="Naati Koli Saaru 3 - Roast the Masala",spk="Ajji shots 1 and 3; Partha shot 4",
 obj="Ajji dry-roasts dry red chillies, coriander seeds, pepper, cumin, cinnamon, cloves and poppy seeds, then onion, dry coconut and garlic; Partha smells the aroma.",
 sb=[sh("roast",0,6000,two(STOVE),"Ajji drops dry red chillies, coriander seeds, peppercorns, cumin, a cinnamon stick, cloves and poppy seeds into a dry iron kadai and stirs; Ajji speaks in her low elderly voice; Partha watches.","ಒಣಮೆಣಸಿನಕಾಯಿ, ಧನಿಯಾ, ಮೆಣಸು, ಜೀರಿಗೆ, ಚಕ್ಕೆ, ಲವಂಗ, ಗಸಗಸೆ ಹುರೀಬೇಕು."),
     br("spice",6000,8000,"Vertical close-up of the iron kadai: dry red chillies, coriander seeds, peppercorns, cumin, a cinnamon stick, cloves and poppy seeds roasting","The spices darken slightly and a little aroma smoke rises."),
     sh("onion",8000,12500,two(STOVE),"Ajji adds sliced onion, grated dry coconut and peeled garlic to the kadai and stirs, speaking in her low elderly voice; Partha watches.","ಆಮೇಲೆ ಈರುಳ್ಳಿ, ಒಣಕೊಬ್ಬರಿ, ಬೆಳ್ಳುಳ್ಳಿ ಹುರೀಬೇಕು."),
     sh("smell",12500,15000,two(STOVE),"Partha sniffs the air with closed eyes and a big smile and speaks in his small child voice; Ajji is silent.","ಘಮ ಘಮ ಅಂತಿದೆ ಅಜ್ಜಿ!")])
C['k4']=dict(t="Naati Koli Saaru 4 - Grind and Fry Chicken",spk="Partha shot 1; Ajji shots 2 and 3",
 obj="Partha hands coriander leaves; Ajji grinds the roasted masala with coriander into a smooth paste; at the stove she fries onion and curry leaves in oil and adds the chicken.",
 sb=[sh("cor",0,2500,two("at the kitchen counter beside a steel mixer grinder"),"Partha holds out a fresh bunch of coriander leaves and speaks in his small child voice; Ajji takes it.","ಇಗೋ ಅಜ್ಜಿ, ಕೊತ್ತಂಬರಿ ಸೊಪ್ಪು!"),
     sh("grind",2500,7500,two("at the kitchen counter beside a steel mixer grinder"),"Ajji puts the roasted masala and coriander leaves into the mixer jar, adds a little water and runs it; she shows a smooth red-brown paste; Ajji speaks in her low elderly voice; Partha watches.","ಹುರಿದಿದ್ದನ್ನ ಕೊತ್ತಂಬರಿ ಜೊತೆ ನುಣ್ಣಗೆ ರುಬ್ಬಬೇಕು."),
     sh("fry",7500,12500,two(STOVE),"Ajji puts sliced onion and curry leaves into hot oil in a big clay pot, then adds the washed chicken pieces and stirs, speaking in her low elderly voice; Partha watches with hands behind his back.","ಎಣ್ಣೆಗೆ ಈರುಳ್ಳಿ, ಕರಿಬೇವು, ಆಮೇಲೆ ಕೋಳಿ ಹಾಕಿ ಬಾಡಿಸ್ಬೇಕು."),
     br("pot",12500,15000,"Vertical close-up into the clay pot: "+CH+" frying with onion and curry leaves in oil, turning golden","Ajji's ladle turns the chicken; it sizzles.")])
C['k5']=dict(t="Naati Koli Saaru 5 - Boil the Saaru",spk="Ajji shots 1 and 4; Partha shot 3",
 obj="Ajji adds the ground masala, water and salt and boils till the chicken is cooked; Partha asks about the mudde; Ajji says it is ready.",
 sb=[sh("masala",0,5000,two(STOVE),"Ajji pours the red-brown masala paste and water into the clay pot of chicken, adds salt and stirs, speaking in her low elderly voice; Partha watches.","ಮಸಾಲೆ, ನೀರು, ಉಪ್ಪು ಹಾಕಿ, ಕೋಳಿ ಬೇಯೋವರ್ಗೂ ಕುದಿಸ್ಬೇಕು."),
     br("boil",5000,7500,"Vertical close-up into the clay pot on the firewood stove: "+SAARU+" bubbling, a few curry leaves floating","The curry bubbles and steam rises."),
     sh("q",7500,9500,two(STOVE),"Partha looks around and asks in his small child voice; Ajji is silent.","ಮುದ್ದೆ ಎಲ್ಲಜ್ಜಿ?"),
     sh("a",9500,13500,two(STOVE),"Ajji points at a covered steel vessel and smiles, speaking in her low elderly voice; Partha grins.","ಮುದ್ದೆ ಆಗ್ಲೇ ರೆಡಿ ಮರಿ! ಬಿಸಿಬಿಸಿ ಬಡಿಸ್ತೀನಿ."),
     br("mudde",13500,15000,"Vertical close-up of smooth round reddish-brown ragi mudde balls in a steel vessel","Steam rises from the mudde.",["mudde_photo"])])
PL="one round smooth reddish-brown ragi mudde and a steel bowl of "+SAARU+", with a few sprigs of curry leaves; nothing else on the plate"
C['k6']=dict(t="Naati Koli Saaru 6 - Eat Together",spk="Ajji shot 1; Partha shot 4",
 obj="Ajji serves hot mudde with country chicken curry and tells Partha how to eat; Partha dips mudde in the saaru and swallows; he says super and asks viewers to like, share and subscribe; both wave.",
 sb=[sh("call",0,4000,two("sitting on a woven mat with banana-leaf plates in front of them"),"Ajji places a plate in front of Partha and speaks in her low elderly voice; Partha looks hungrily at the plate.","ಬಾ ಪಾರ್ಥಾ, ಮುದ್ದೆ ಮುರ್ದು ಸಾರಲ್ಲಿ ಅದ್ದಿ ನುಂಗು."),
     br("plate",4000,6500,"Vertical top-down close-up of a banana leaf: "+PL,"Steam rises from the mudde; the saaru ripples.",["mudde_photo"]),
     sh("eat",6500,10000,two("sitting together on the mat with the plates"),"Partha pinches a small piece of mudde, dips it in the red saaru, puts it in his mouth, closes his lips and swallows it whole; nothing comes out of his mouth; Ajji watches lovingly.","",it="Taste reaction."),
     sh("cta",10000,15000,two("sitting together on the mat, Partha with a clean mouth and big smile"),"Partha gives a thumbs up and speaks in his small child voice; then both wave at the camera.","ಸೂಪರ್ ಅಜ್ಜಿ! ಬಾಡೂಟ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",it="Call to action.")])
k=sys.argv[1];c=C[k];s=copy.deepcopy(T)
s['brief']['objective']=c['obj'];s['output']['duration_seconds']=15;s['storyboard']=c['sb']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha cooking a Mandya-style Sunday country-chicken curry (naati koli saaru) with ragi mudde together in an old village kitchen."
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='k6' else "none"
s['visual_direction']['concept']="A Mandya Sunday feast: grandmother and grandson cook naati koli saaru and mudde together, side by side, sharing every step."
s['visual_direction']['continuity']="Exactly one Ajji (left) and exactly one Partha (right), together in every people shot, never duplicated, no third person. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, no glasses. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."
s['audio']['voice_direction']=f"Two voices: Ajji is a 70-year-old grandmother, low warm voice; Partha is a 5-year-old boy, high bright voice. {c['spk']}. Slow, very clear everyday Mandya Kannada; full vowels, held double consonants."
assert len(s['audio']['voice_direction'])<=300
s['audio']['ambience']="Firewood crackle, sizzling, bubbling curry, mixer whirr where shown."
s['constraints']=["Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji. Food close-ups have no people.",
 "Partha never touches the stove, fire, hot pot, kadai, ladle, mixer blade or raw chicken; he stays a safe step away from the fire.",
 "Each line is spoken only by the character the action names, in that character's own voice: grandmother low and elderly, boy high and childlike.",
 "Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere.",
 "No ginger and no lemon anywhere, not even in background bowls or on the plate.",
 "No live chickens, feathers, blood or bones being chewed; only cleaned chicken pieces and cooked curry.",
 "No round green seeds, peas, green gram or moong anywhere.",
 "Ajji never wears glasses or spectacles.",
 "No fire or flame anywhere near Partha; any stove fire stays behind Ajji on the left side."]
if k=='k6': s['constraints'].append("Partha SWALLOWS the mudde; nothing ever comes out of his mouth, no food on his lips.")
keep=['duo','partha']+(['mudde_photo'] if k in('k5','k6') else [])
s['reference_images']=[r for r in s['reference_images'] if r['id'] in keep]
s['reference_images'][0]['preserve_details']=["Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"]
s['assumptions']=["Common Mandya home method for naati koli saaru, without ginger per the channel's rule; visuals are original."]
for x in s['storyboard']:
    assert len(x['framing'])<=350 and len(x['action'])<=600,(x['id'],len(x['framing']))
    w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(x['id'],w)
assert s['storyboard'][-1]['end_ms']==15000
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=False)
print(k,'ok',[r['id'] for r in s['reference_images']])
