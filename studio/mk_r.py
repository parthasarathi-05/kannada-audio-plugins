import json,copy,sys
T=json.load(open('spec_n2b.json'))['production_spec']
U=json.load(open('spec_u4b.json'))['production_spec']
L="tiny round fingernail-sized moringa leaflets"
D="yellow toor dal"
W="Warm golden window light and firelight."
def sh(i,a,b,fr,ac,dl,refs,intent="Step."):
    return dict(id=i,start_ms=a,end_ms=b,intention=intent,framing=fr,action=ac,camera_movement="Slow push-in.",lighting=W,reference_ids=refs,dialogue=dl,transition="cut")
def aj(i,a,b,where,ac,dl): return sh(i,a,b,f"Vertical single medium shot of the one grandmother, Ajji, completely alone {where}, facing camera; no other person visible.",ac,dl,["duo"])
def br(i,a,b,fr,ac): return sh(i,a,b,fr+"; no people.",ac,"",[],"Food close-up.")
STONE="a traditional olakallu: a heavy round black stone mortar with a deep hollow in the centre, ground with a tall cylindrical stone pestle turned by hand"
C={}
C['rA']=dict(t="Upsaaru Recipe A - Boil with Green Chillies",dur=15,
 obj="Ajji puts drumstick leaves and toor dal into water to boil, adds four green chillies, the pot boils, then she lifts the boiled green chillies out to cool.",
 sb=[aj("a_add",0,4500,"at the firewood stove","Ajji tips a bowl of "+D+" and a bowl of "+L+" into a big aluminium pot of water on the stove.","ನುಗ್ಗೆಸೊಪ್ಪು, ಬೇಳೆ ನೀರಲ್ಲಿ ಹಾಕಿ ಬೇಯಿಸ್ಬೇಕು."),
     aj("a_chilli",4500,8500,"at the firewood stove","Ajji holds up exactly four whole fresh green chillies, then drops them into the pot.","ಜೊತೆಗೆ ನಾಲ್ಕು ಹಸಿಮೆಣಸಿನಕಾಯಿ ಹಾಕ್ಬೇಕು."),
     br("boil",8500,11000,"Vertical close-up of the aluminium pot on the firewood stove: "+D+", "+L+" and exactly four whole green chillies boiling in plenty of water; nothing else in the pot","Bubbles rise; the dal, leaflets and four green chillies roll in the water."),
     aj("a_take",11000,15000,"at the firewood stove","Ajji lifts the four boiled green chillies out of the pot with a ladle and puts them on a small steel plate to cool.","ಬೆಂದ್ಮೇಲೆ ಮೆಣಸಿನಕಾಯಿ ತೆಗ್ದು ಆರೋಕೆ ಇಡ್ಬೇಕು.")],
 vd="Nuggesoppu bele neeralli haaki beyisbeku, naalku hasimenasinakaayi haakbeku, bendmele menasinakaayi tegdu aaroke idbeku: clear.")
C['rB']=dict(t="Upsaaru Recipe B - Grind Khara on Olakallu",dur=15,
 obj="Ajji grinds the cooled boiled green chillies with garlic, a little pepper and cumin in the olakallu stone mortar, puts the khara paste into a bowl, then rinses the stone with water and pours that water into the drained cooking water.",
 sb=[aj("a_grind",0,5500,"sitting on the kitchen floor at "+STONE,"Ajji adds garlic cloves, a few black peppercorns and cumin to the four boiled green chillies in the hollow of the stone mortar and grinds them by turning the stone pestle.","ಆರಿದ ಮೆಣಸಿನಕಾಯಿಗೆ ಬೆಳ್ಳುಳ್ಳಿ, ಸ್ವಲ್ಪ ಮೆಣಸು, ಜೀರಿಗೆ ಹಾಕಿ ಒಳಕಲ್ಲಲ್ಲಿ ಅರೀಬೇಕು."),
     br("paste",5500,8000,"Vertical close-up looking into the hollow of "+STONE+": a coarse pale-green paste of green chilli, garlic, pepper and cumin","The stone pestle turns and the green paste gets smoother."),
     aj("a_bowl",8000,11000,"sitting at the stone mortar","Ajji scoops the green khara paste out of the stone mortar into a small steel bowl.","ಈ ಖಾರನ ಬೌಲಲ್ಲಿ ಹಾಕ್ಕೋಬೇಕು."),
     aj("a_wash",11000,15000,"next to the stone mortar","Ajji pours a little water into the stone mortar, swirls it, and pours that cloudy green water into a steel vessel of thin yellow dal cooking water.","ಕಲ್ಲು ತೊಳೆದ ನೀರು ಕಟ್ಟಿಗೆ ಹಾಕಿದ್ರೆ ರುಚಿ ಜಾಸ್ತಿ!")],
 vd="Aarida menasinakaayige bellulli, swalpa menasu, jeerige haaki olakallalli areebeku, khaarana bowlalli haakkobeku, kallu toleda neeru kattige haakidre ruchi jaasti: clear.")
C['rC']=dict(t="Upsaaru Recipe C - Tempering Soppu Bele",dur=15,
 obj="Ajji cuts onion, heats oil and adds mustard, curry leaves, one green chilli and onion, sautes, then adds the drained toor dal and drumstick leaves.",
 sb=[aj("a_onion",0,4000,"sitting with a chopping board","Ajji chops a red onion into small pieces on a wooden board.","ಈಗ ಸೊಪ್ಪು ಬೇಳೆಗೆ ಒಗ್ಗರಣೆ. ಮೊದ್ಲು ಈರುಳ್ಳಿ ಹೆಚ್ಕೋಬೇಕು."),
     aj("a_temper",4000,9000,"at the firewood stove with an iron kadai","Ajji drops mustard seeds, curry leaves, one slit green chilli and the chopped onion into hot oil in the kadai.","ಎಣ್ಣೆ ಕಾಯ್ಸಿ, ಸಾಸಿವೆ, ಕರಿಬೇವು, ಒಂದು ಮೆಣಸಿನಕಾಯಿ, ಈರುಳ್ಳಿ ಹಾಕಿ ಬಾಡಿಸ್ಬೇಕು."),
     br("pan",9000,11500,"Vertical close-up of the iron kadai: mustard seeds popping, curry leaves, one slit green chilli and chopped onion turning soft in oil","The mustard seeds pop and the onion softens."),
     aj("a_add",11500,15000,"at the firewood stove with the kadai","Ajji tips the drained "+D+" and "+L+" into the kadai and stirs.","ಆಮೇಲೆ ಸೊಪ್ಪು ಬೇಳೆ ಹಾಕಿದ್ರೆ ಉಪ್ಸಾರು ರೆಡಿ!")],
 vd="Eega soppu belege oggarane, modlu eerulli hechkobeku, enne kaaysi, saasive, karibevu, ondu menasinakaayi, baadisbeku, aamele soppu bele: clear.")
PL="one smooth round reddish-brown ragi mudde, a steel bowl of thin clear pale golden upsaaru broth, a small steel bowl of coarse green chilli-garlic khara paste, and a heap of yellow toor dal with "+L+", soft onion, mustard seeds and curry leaves (no coconut, no tomato)"
C['rD']=dict(t="Upsaaru Recipe D - Eat and Subscribe",dur=13,
 obj="Close-up of the plate; Partha dips a small piece of mudde in the upsaaru, eats and swallows; Partha says super, and if you liked mudde upsaaru, like, share and subscribe.",
 sb=[br("plate",0,3000,"Vertical top-down close-up of a brass plate on a banana leaf: "+PL,"Steam rises from the mudde; the upsaaru ripples."),
     sh("p_eat",3000,7000,"Vertical single close-up of the one boy, Partha, completely alone sitting on the mat with the plate in front of him ("+PL+"); no other person visible.","Partha pinches a small piece of mudde, dips it in the upsaaru, puts it in his mouth, closes his lips, and swallows it whole in one gulp; his throat bobs; nothing comes out of his mouth; then his eyes go wide with delight.","",["partha","duo"],"Taste reaction."),
     sh("p_cta",7000,13000,"Vertical single medium shot of the one boy, Partha, completely alone sitting on the mat, facing camera, clean mouth, big smile; no other person visible.","Partha gives a thumbs up, then waves.","ಸೂಪರ್ ಅಜ್ಜಿ! ಮುದ್ದೆ ಉಪ್ಸಾರು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",["partha","duo"],"Call to action.")],
 vd="Bright five-year-old boy. Super ajji, mudde upsaaru ishta aadre, like, share, subscribe maadi: clear.")
k=sys.argv[1];c=C[k]
s=copy.deepcopy(U if k=='rD' else T)
s['brief']['objective']=c['obj'];s['output']['duration_seconds']=c['dur'];s['storyboard']=c['sb']
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='rD' else "none"
s['visual_direction']['concept']="Cosy grandmother cooking Mandya-style bele nugge soppu upsaaru step by step with satisfying close food shots."
base="Same voices: warm grandmother and bright five-year-old boy. Speak slowly and very clearly in everyday Mandya Kannada. Full vowels, hold double consonants. "
s['audio']['voice_direction']=(base+c['vd'])[:300]
s['constraints']=[x for x in s['constraints'] if not x.startswith("No ginger")]+["No ginger, lemon, green gram, tomato, tamarind, coconut, dry red chillies or coriander anywhere; the dal is yellow toor dal, the greens are tiny round drumstick leaflets, the chillies are fresh green chillies."]
s['assumptions']=["Recipe steps exactly as given by the channel owner; visuals are original."]
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=False)
print(k,len(s['audio']['voice_direction']),max(len(x) for x in s['constraints']))
