import json,copy,sys
T=json.load(open('spec_rD.json'))
W="Warm golden window light and firelight."
L="tiny flat round green drumstick leaflets"
def two(where): return f"Vertical medium two-shot of exactly two people, the one grandmother Ajji and the one boy Partha together {where}, both facing camera; no other person."
def sh(i,a,b,fr,ac,dl,refs=["duo","partha"],it="Step."):
    return dict(id=i,start_ms=a,end_ms=b,intention=it,framing=fr,action=ac,camera_movement="Slow push-in.",lighting=W,reference_ids=refs,dialogue=dl,transition="cut")
def br(i,a,b,fr,ac): return sh(i,a,b,fr+"; no people.",ac,"",[],"Food close-up.")
STONE="a traditional olakallu (heavy round black stone mortar with a deep hollow and a tall cylindrical stone pestle)"
C={}
C['t1']=dict(t="Upsaaru Together 1 - Soppu, Bele, Chillies",obj="Partha and Ajji pluck drumstick leaves together; Partha asks what is cooking, Ajji says bele nugge soppu upsaaru; at the stove Ajji adds dal and leaves to water while Partha hands her four green chillies.",
 sb=[sh("s_ask",0,3500,two("sitting on a floor mat by the window, a steel bowl and leafy drumstick sprigs between them"),"Both strip "+L+" off thin stems into the bowl; Partha looks up at Ajji and asks.","ಅಜ್ಜಿ, ಇವತ್ತು ಏನಡುಗೆ?"),
     sh("s_ans",3500,7500,two("sitting on the same floor mat by the window"),"Ajji smiles and lifts a leafy drumstick sprig while Partha listens happily.","ಮಂಡ್ಯ ಸ್ಪೆಷಲ್, ಬೇಳೆ ನುಗ್ಗೆಸೊಪ್ಪಿನ ಉಪ್ಸಾರು!"),
     sh("s_pot",7500,11500,two("in the kitchen, Ajji at the firewood stove and Partha standing a safe step away from it"),"Ajji tips yellow toor dal and the bowl of "+L+" into a big aluminium pot of water; Partha watches holding a small steel plate.","ನುಗ್ಗೆಸೊಪ್ಪು, ಬೇಳೆ ನೀರಲ್ಲಿ ಹಾಕಿ ಬೇಯಿಸ್ಬೇಕು."),
     sh("s_chilli",11500,15000,two("in the kitchen, Partha a safe step away from the stove"),"Partha holds out a small steel plate with exactly four whole green chillies; Ajji takes them and drops them into the pot.","ಇಗೋ ಅಜ್ಜಿ, ನಾಲ್ಕು ಹಸಿಮೆಣಸಿನಕಾಯಿ!")],
 vd="Warm grandmother and bright five-year-old boy. Ajji, ivattu enaduge; Mandya special, bele nuggesoppina upsaaru; nuggesoppu bele neeralli haaki beyisbeku; igo ajji, naalku hasimenasinakaayi: clear.")
C['t2']=dict(t="Upsaaru Together 2 - Take Chillies, Drain",obj="The pot boils; Ajji takes the green chillies out to cool while Partha watches; Ajji drains the water, the upsaaru base; Partha asks what happens to the dal and leaves and Ajji says she will temper them later.",
 sb=[br("boil",0,2500,"Vertical close-up of the aluminium pot on the firewood stove: yellow toor dal, "+L+" and exactly four whole green chillies boiling in water; nothing else in the pot","Bubbles rise; the chillies roll in the water."),
     sh("s_take",2500,7000,two("in the kitchen, Ajji at the stove and Partha a safe step away"),"Ajji lifts the four boiled green chillies out with a ladle onto a small steel plate; Partha leans in to look, hands behind his back.","ಬೆಂದ್ಮೇಲೆ ಮೆಣಸಿನಕಾಯಿ ತೆಗ್ದು ಆರೋಕೆ ಇಡ್ಬೇಕು."),
     sh("s_drain",7000,11500,two("in the kitchen away from the fire, Partha a step back"),"Ajji pours the cooked water through a steel sieve into another vessel; yellow dal and leaflets stay in the sieve; Partha watches.","ನೀರು ಬೇರೆ ಬಸೀಬೇಕು. ಅದೇ ಉಪ್ಸಾರಿನ ಕಟ್ಟು."),
     sh("s_q",11500,13500,two("in the kitchen away from the fire"),"Partha points at the sieve of dal and leaves and asks.","ಬೇಳೆ ಸೊಪ್ಪು ಏನ್ ಮಾಡ್ತೀಯ ಅಜ್ಜಿ?"),
     sh("s_a",13500,15000,two("in the kitchen away from the fire"),"Ajji winks and pats his head.","ಆಮೇಲೆ ಒಗ್ಗರಣೆ!")],
 vd="Warm grandmother and bright five-year-old boy. Bendmele menasinakaayi tegdu aaroke idbeku; neeru bere baseebeku, upsaarina kattu; bele soppu en maadteeya ajji; aamele oggarane: clear.")
C['t3']=dict(t="Upsaaru Together 3 - Olakallu Khara",obj="Ajji grinds the cooled chillies with garlic, pepper and cumin on the olakallu while Partha sits beside her helping; the khara goes into a bowl Partha holds; Ajji pours the stone-rinsing water into the kattu.",
 sb=[sh("s_grind",0,5500,two("sitting on the kitchen floor at "+STONE),"Partha drops garlic cloves from a small bowl into the hollow; Ajji turns the stone pestle, grinding the four green chillies with garlic, peppercorns and cumin.","ಆರಿದ ಮೆಣಸಿನಕಾಯಿಗೆ ಬೆಳ್ಳುಳ್ಳಿ, ಸ್ವಲ್ಪ ಮೆಣಸು, ಜೀರಿಗೆ ಹಾಕಿ ಒಳಕಲ್ಲಲ್ಲಿ ಅರೀಬೇಕು."),
     br("paste",5500,7500,"Vertical close-up looking into the hollow of "+STONE+": a coarse pale-green paste of green chilli, garlic, pepper and cumin","The pestle turns and the paste gets smoother."),
     sh("s_bowl",7500,10500,two("sitting at the stone mortar"),"Partha holds a small steel bowl; Ajji scoops the green khara paste into it.","ಈ ಖಾರನ ಬೌಲಲ್ಲಿ ಹಾಕ್ಕೋಬೇಕು."),
     sh("s_wash",10500,15000,two("sitting next to the stone mortar"),"Ajji pours a little water into the stone mortar, swirls it and pours the cloudy green water into the steel vessel of thin yellow kattu; Partha watches wide-eyed.","ಕಲ್ಲು ತೊಳೆದ ನೀರು ಕಟ್ಟಿಗೆ ಹಾಕಿದ್ರೆ ರುಚಿ ಜಾಸ್ತಿ!")],
 vd="Warm grandmother voice. Aarida menasinakaayige bellulli, swalpa menasu, jeerige haaki olakallalli areebeku; khaarana bowlalli haakkobeku; kallu toleda neeru kattige haakidre ruchi jaasti: clear.")
C['t4']=dict(t="Upsaaru Together 4 - Oggarane",obj="Ajji chops onion with Partha beside her; at the stove she tempers mustard, curry leaves, one green chilli and onion in oil while Partha watches from a safe distance; she adds the dal and leaves and Partha claps.",
 sb=[sh("s_onion",0,4000,two("sitting together with a wooden chopping board"),"Ajji chops a red onion; Partha holds a sprig of curry leaves ready.","ಈಗ ಸೊಪ್ಪು ಬೇಳೆಗೆ ಒಗ್ಗರಣೆ. ಮೊದ್ಲು ಈರುಳ್ಳಿ ಹೆಚ್ಕೋಬೇಕು."),
     sh("s_temper",4000,9000,two("in the kitchen, Ajji at the firewood stove with an iron kadai and Partha standing a safe step back"),"Ajji drops mustard seeds, curry leaves, one slit green chilli and the chopped onion into hot oil; Partha watches with hands behind his back.","ಎಣ್ಣೆ ಕಾಯ್ಸಿ, ಸಾಸಿವೆ, ಕರಿಬೇವು, ಒಂದು ಮೆಣಸಿನಕಾಯಿ, ಈರುಳ್ಳಿ ಹಾಕಿ ಬಾಡಿಸ್ಬೇಕು."),
     br("pan",9000,11000,"Vertical close-up of the iron kadai: mustard seeds popping, curry leaves, one slit green chilli and chopped onion softening in oil","The seeds pop and the onion softens."),
     sh("s_add",11000,15000,two("in the kitchen, Ajji at the stove and Partha a safe step back"),"Ajji tips the drained yellow toor dal and "+L+" into the kadai and stirs; Partha claps happily.","ಆಮೇಲೆ ಸೊಪ್ಪು ಬೇಳೆ ಹಾಕಿದ್ರೆ ಉಪ್ಸಾರು ರೆಡಿ!")],
 vd="Warm grandmother voice. Eega soppu belege oggarane, modlu eerulli hechkobeku; enne kaaysi, saasive, karibevu, ondu menasinakaayi, eerulli haaki baadisbeku; aamele soppu bele haakidre upsaaru ready: clear.")
PL="one round reddish-brown ragi mudde, a steel bowl of thin clear pale golden upsaaru, a small steel bowl of coarse green chilli-garlic khara paste, and a heap of yellow toor dal with "+L+", soft onion, mustard seeds and curry leaves"
C['t5']=dict(t="Upsaaru Together 5 - Eat Together",obj="Ajji serves hot mudde and calls Partha to eat; close-up of the plate; Partha eats and swallows with Ajji beside him; Partha says super and asks viewers to like, share and subscribe, both waving.",
 sb=[sh("s_call",0,3500,two("sitting together on a woven mat on the floor, banana-leaf plates in front of them"),"Ajji places a plate in front of Partha and smiles at him.","ಬಿಸಿ ಮುದ್ದೆ ರೆಡಿ. ಬಾ ಪಾರ್ಥಾ, ಊಟ ಮಾಡು."),
     br("plate",3500,6000,"Vertical top-down close-up of a brass plate on a banana leaf: "+PL,"Steam rises from the mudde; the upsaaru ripples."),
     sh("s_eat",6000,9500,two("sitting together on the mat with the plates"),"Partha pinches a small piece of mudde, dips it in upsaaru, puts it in his mouth, closes his lips and swallows it whole; nothing comes out of his mouth; Ajji watches lovingly.","",it="Taste reaction."),
     sh("s_cta",9500,15000,two("sitting together on the mat, Partha with a clean mouth and big smile"),"Partha gives a thumbs up and speaks; then both wave at the camera.","ಸೂಪರ್ ಅಜ್ಜಿ! ಮುದ್ದೆ ಉಪ್ಸಾರು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",it="Call to action.")],
 vd="Warm grandmother and bright five-year-old boy. Bisi mudde ready, baa Paarthaa, oota maadu; super ajji, mudde upsaaru ishta aadre like, share, subscribe maadi: clear.")
k=sys.argv[1];c=C[k];s=copy.deepcopy(T)
s['brief']['objective']=c['obj'];s['output']['duration_seconds']=15;s['storyboard']=c['sb']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha cooking Mandya-style toor dal and drumstick leaf upsaaru together in an old village kitchen."
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='t5' else "none"
s['visual_direction']['concept']="Grandmother and grandson cook Mandya-style bele nugge soppu upsaaru together, side by side, sharing every step."
s['visual_direction']['continuity']="Exactly one Ajji and exactly one Partha, together in every people shot, never duplicated, no third person. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."
s['audio']['voice_direction']=("Same voices. Slow, very clear everyday Mandya Kannada; full vowels, held double consonants. "+c['vd'])[:300]
s['audio']['ambience']="Firewood crackle, bubbling, tempering sizzle."
s['constraints']=["Exactly one Ajji and exactly one Partha appear together in each people shot; never a duplicate of either, no other people.",
 "Partha never touches the stove, fire, hot pot, kadai or ladle; he stays a safe step away from the fire.",
 "Speech must be the exact Kannada lines, clear and conversational; the character named in the action as speaking is the one talking.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere.",
 "Each spoken line is spoken entirely within its own shot.",
 "Drumstick leaves always appear as tiny flat round leaflets on thin stems; no large leaves.",
 "No ginger, lemon, tamarind, coconut, tomato, dry red chillies or coriander anywhere; the dal is yellow toor dal, the chillies are fresh green chillies.",
 "No round green seeds, peas, green gram or moong anywhere, not even in background bowls."]
if k=='t5': s['constraints'].append("Partha SWALLOWS the mudde; nothing ever comes out of his mouth, no food on his lips.")
s['reference_images']=[r for r in s['reference_images'] if r['id'] in (['duo','partha','mudde_photo','plate_photo'] if k=='t5' else ['duo','partha'])]
s['reference_images'][0]['preserve_details']=["Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"]
if k=='t5':
    for x in s['storyboard']:
        if x['id']=='plate': x['reference_ids']=['mudde_photo','plate_photo']
s['assumptions']=["Recipe steps exactly as given by the channel owner; visuals are original."]
for x in s['storyboard']: assert len(x['framing'])<=350 and len(x['action'])<=600,(x['id'],len(x['framing']))
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=False)
