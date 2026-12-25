import json,copy,sys
T=json.load(open('spec_rD.json'))
W="Soft early-morning winter sunlight through the wooden window, light mist, warm firelight from the stove."
NG=" Ajji has bare eyes with no glasses."
def two(where): return f"Vertical medium two-shot: Ajji (bare eyes, NO glasses) on the LEFT and the single boy Partha on the RIGHT, together {where}; only these two people, nobody else."
def sh(i,a,b,fr,ac,dl,refs=["duo","partha"],it="Step."):
    return dict(id=i,start_ms=a,end_ms=b,intention=it,framing=fr,action=ac+(NG if refs else ""),camera_movement="Slow push-in.",lighting=W,reference_ids=refs,dialogue=dl,transition="cut")
def br(i,a,b,fr,ac): return sh(i,a,b,fr+"; no people, no hands.",ac,"",[],"Food close-up.")
CNT="at a low wooden counter by the window, the firewood stove far away at the left edge behind Ajji, nothing hot near Partha, a big steel bowl in front of them"
STOVE="in the village kitchen, Ajji at the firewood stove at the far left edge, Partha standing by the window two steps away from the fire"
MAT="sitting on a woven floor mat in the village kitchen"
DOUGH="soft white rice-flour dough speckled with chopped onion, feathery green dill leaves, coriander leaves, grated white coconut and a few cumin seeds"
ROTTI="thin round off-white rice-flour rotti speckled with green dill and onion bits, with golden crisp brown spots and a few small holes"
CHUT="a small steel bowl of smooth white coconut chutney topped with mustard seeds and curry leaves"
C={}
C['a1']=dict(t="Akki Rotti 1 - Breakfast Request",spk="Partha shots 1 and 3; Ajji shots 2 and 4",
 obj="Thursday morning: Partha says he is hungry and asks what breakfast is; Ajji says dill-leaf rice rotti; Partha wants to help; Ajji asks him to wash the dill leaves.",
 sb=[sh("q",0,3500,two(MAT),"Partha, the little boy, rubs his tummy and asks in his small child voice; Ajji is silent.","ಅಜ್ಜಿ, ಹಸಿವಾಗ್ತಿದೆ! ತಿಂಡಿ ಏನು?",it="Hook question."),
     sh("a",3500,7500,two(MAT),"Ajji, the grandmother, smiles warmly and answers in her low elderly voice; Partha listens.","ಇವತ್ತು ಸಬ್ಬಸಿಗೆ ಸೊಪ್ಪಿನ ಅಕ್ಕಿ ರೊಟ್ಟಿ!"),
     sh("p",7500,10000,two(MAT),"Partha claps his hands and speaks in his small child voice; Ajji is silent.","ಹೈ! ನಾನೂ ಮಾಡ್ತೀನಿ!"),
     sh("dill",10000,15000,two(CNT.replace("a big steel bowl","a steel bowl of cold water")),"Ajji hands Partha a fresh bunch of feathery green dill leaves and speaks in her low elderly voice; Partha dips the dill into the bowl of cold water and swishes it.","ಬಾ ಮರಿ, ಸೊಪ್ಪು ತೊಳೆದು ಕೊಡು.")])
C['a2']=dict(t="Akki Rotti 2 - Mix the Dough",spk="Ajji shots 1 and 4; Partha shot 3",
 obj="Ajji puts rice flour in a bowl with chopped onion, dill and coriander; Partha adds grated coconut; Ajji adds green chilli, cumin and salt, pours lukewarm water and mixes a soft dough.",
 sb=[sh("add",0,5000,two(CNT),"Ajji tips finely chopped onion, chopped dill leaves and coriander leaves onto a heap of white rice flour in the steel bowl and speaks in her low elderly voice; Partha watches.","ಅಕ್ಕಿ ಹಿಟ್ಟಿಗೆ ಈರುಳ್ಳಿ, ಸಬ್ಬಸಿಗೆ, ಕೊತ್ತಂಬರಿ ಹಾಕ್ತೀನಿ."),
     br("bowl",5000,7000,"Vertical top-down close-up of the steel bowl: white rice flour with chopped onion, feathery green dill and coriander leaves on top","A small handful of grated white coconut falls into the bowl."),
     sh("coco",7000,9500,two(CNT),"Partha sprinkles grated white coconut from a small steel plate into the bowl and speaks in his small child voice; Ajji is silent.","ಕಾಯಿತುರಿ ನಾನು ಹಾಕ್ತೀನಿ!"),
     sh("mix",9500,15000,two(CNT),"Ajji adds chopped green chilli, cumin seeds and salt, pours a little lukewarm water from a steel tumbler and kneads a soft dough with her hand, speaking in her low elderly voice; Partha watches.","ಮೆಣಸಿನಕಾಯಿ, ಜೀರಿಗೆ, ಉಪ್ಪು ಹಾಕಿ, ಉಗುರುಬೆಚ್ಚಗಿನ ನೀರಲ್ಲಿ ಕಲಿಸ್ತೀನಿ.")])
C['a3']=dict(t="Akki Rotti 3 - Pat and Cook",spk="Ajji shots 1, 3 and 4; Partha shot 2",
 obj="Ajji pats the dough thin on an oiled banana leaf and pokes small holes; Partha asks why; Ajji says for oil so it cooks well; at the stove she cooks it on an iron tava with oil on both sides.",
 sb=[sh("pat",0,4500,two(CNT),"Ajji presses a ball of "+DOUGH+" into a thin round on an oiled green banana leaf with her fingers, then pokes three small holes in it, speaking in her low elderly voice; Partha watches closely.","ಬಾಳೆಎಲೆ ಮೇಲೆ ತೆಳ್ಳಗೆ ತಟ್ಟಬೇಕು."),
     sh("why",4500,7000,two(CNT),"Partha points at the small holes and asks in his small child voice; Ajji is silent.","ತೂತು ಯಾಕಜ್ಜಿ?"),
     sh("ans",7000,10500,two(CNT),"Ajji smiles and answers in her low elderly voice; Partha nods.","ಎಣ್ಣೆ ಹಾಕೋಕೆ ಮರಿ, ಚೆನ್ನಾಗಿ ಬೇಯುತ್ತೆ."),
     sh("tava",10500,15000,two(STOVE),"Ajji flips the patted rotti from the banana leaf onto a hot black iron tava, drizzles oil into the holes and around the edge, speaking in her low elderly voice; Partha watches from the window.","ಕಾವಲಿ ಮೇಲೆ ಎಣ್ಣೆ ಹಾಕಿ, ಎರಡೂ ಕಡೆ ಬೇಯಿಸ್ಬೇಕು.")])
PL="one "+ROTTI+" on a banana leaf with "+CHUT+" beside it; nothing else"
C['a4']=dict(t="Akki Rotti 4 - Eat Together",spk="Ajji shot 1; Partha shot 4",
 obj="Ajji serves the hot crisp akki rotti with coconut chutney; Partha tears a piece, dips it in chutney and eats; he says it is crisp and asks viewers to like, share and subscribe; both wave.",
 sb=[sh("serve",0,3500,two(MAT+" with banana-leaf plates in front of them"),"Ajji places a banana-leaf plate with a rotti and chutney in front of Partha and speaks in her low elderly voice; Partha looks at it hungrily.","ಬಿಸಿಬಿಸಿ ಅಕ್ಕಿ ರೊಟ್ಟಿ, ಕಾಯಿ ಚಟ್ನಿ ರೆಡಿ!"),
     br("plate",3500,6000,"Vertical top-down close-up of a banana leaf: "+PL,"Steam rises from the crisp rotti."),
     sh("eat",6000,9500,two(MAT+" with the plates"),"Partha tears a small piece of rotti, dips it in the white chutney, puts it fully in his mouth, closes his lips and chews happily; nothing comes out of his mouth; Ajji watches lovingly.","",it="Taste reaction."),
     sh("cta",9500,15000,two(MAT+", Partha with a clean mouth and big smile"),"Partha gives a thumbs up and speaks in his small child voice; then both wave at the camera.","ಗರಿಗರಿ ಆಗಿದೆ ಅಜ್ಜಿ! ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",it="Call to action.")])
k=sys.argv[1];c=C[k];s=copy.deepcopy(T)
s['brief']['objective']=c['obj'];s['output']['duration_seconds']=15;s['storyboard']=c['sb']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha making Mandya-style dill-leaf rice rotti (sabbasige soppina akki rotti) with coconut chutney for breakfast in an old village kitchen."
s['brief']['verified_claims']=[]
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='a4' else "none"
s['visual_direction']['concept']="A winter-morning breakfast in a Mandya village kitchen: grandmother and grandson make akki rotti together, side by side."
s['visual_direction']['continuity']="Exactly one Ajji (left) and exactly one Partha (right), together in every people shot, never duplicated, no third person. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes with NO glasses. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."
s['audio']['voice_direction']=f"Two voices: Ajji is a 70-year-old grandmother, low warm voice; Partha is a 5-year-old boy, high bright voice. {c['spk']}. Slow, very clear everyday Mandya Kannada; full vowels, held double consonants."
assert len(s['audio']['voice_direction'])<=300
s['audio']['music']="Light cheerful original village-morning instrumental, soft flute, kept low under speech; no singing."
s['audio']['ambience']="Morning birds, water splash, soft patting of dough, sizzle on the tava where shown."
s['constraints']=["Ajji NEVER wears glasses, spectacles or reading glasses at any moment in any shot; her eyes are always bare, exactly like the reference image.",
 "Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji. Food close-ups have no people.",
 "Partha never touches the stove, fire, hot tava, oil or knife; he stays a safe step away from the fire.",
 "Each line is spoken only by the character the action names, in that character's own voice: grandmother low and elderly, boy high and childlike.",
 "Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere.",
 "No ginger and no lemon anywhere, not even in background bowls or on the plate.",
 "No round green seeds, peas, green gram or moong anywhere.",
 "No meat, eggs or other dishes anywhere; only the rotti ingredients and coconut chutney.",
 "No fire or flame anywhere near Partha; any stove fire stays behind Ajji on the left side."]
if k=='a4': s['constraints'].append("Partha chews and swallows; nothing ever comes out of or hangs from his mouth, no food on his lips.")
s['reference_images']=[r for r in s['reference_images'] if r['id'] in ('duo','partha')]
s['reference_images'][0]['preserve_details']=["Ajji never wears glasses or spectacles; bare eyes","Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"]
s['assumptions']=["Common Mandya home method for akki rotti, without ginger per the channel's rule; visuals are original."]
for x in s['storyboard']:
    assert len(x['framing'])<=350 and len(x['action'])<=600,(x['id'],len(x['framing']),len(x['action']))
    w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(x['id'],w)
assert s['storyboard'][-1]['end_ms']==15000
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=False)
print(k,'ok',[r['id'] for r in s['reference_images']], len(json.dumps(s)))
