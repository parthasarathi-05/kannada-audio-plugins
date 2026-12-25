import json,copy,sys
T=json.load(open('spec_a1.json'))
W="Soft blue-gold light of early dawn in the courtyard, the small lamp glowing on the rangoli in front of them."
NG=" Ajji's face is exactly like the reference image, her eyes uncovered and clearly visible."
FR="Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, sitting together on the front veranda step (jagali) at dawn; a fresh rangoli with one small lit clay lamp lies on the ground a few steps in front of them; only these two people."
def sh(i,a,b,ac,dl,it="Story beat."):
    return dict(id=i,start_ms=a,end_ms=b,intention=it,framing=FR,action=ac+NG,camera_movement="Slow push-in.",lighting=W,reference_ids=["duo","partha"],dialogue=dl,transition="cut")
def br(i,a,b,fr,ac): return dict(id=i,start_ms=a,end_ms=b,intention="Storybook picture.",framing=fr+"; no people, no idols, no deity statues or pictures.",action=ac,camera_movement="Slow push-in.",lighting="Soft golden dawn light with lamp glow and gentle mist.",reference_ids=[],dialogue="",transition="cut")
A=lambda act:"Ajji, the grandmother, "+act+" and speaks in her low elderly voice; Partha listens silently."
P=lambda act:"Partha, the little boy, "+act+" and speaks in his small child voice; Ajji is silent."
C={}
C['v1']=dict(t="Vaikuntha Ekadashi 1 - What is it",spk="Partha shot 1; Ajji shots 2 and 4",
 obj="At dawn in Dhanurmasa, Partha asks what Vaikuntha Ekadashi is; Ajji says it is the Ekadashi that comes in Dhanurmasa, this time on December 20; picture of a South Indian temple tower at dawn; Ajji says on that day the Vaikuntha door is opened in Vishnu temples.",
 sb=[sh("q",0,3000,P("sits up eagerly on the step"),"ಅಜ್ಜಿ, ವೈಕುಂಠ ಏಕಾದಶಿ ಅಂದ್ರೆ ಏನು?",it="Hook question."),
     sh("a",3000,8000,A("smiles warmly with her hands in her lap"),"ಧನುರ್ಮಾಸದಲ್ಲಿ ಬರೋ ಏಕಾದಶಿ ಮರಿ. ಈ ಸಲ ಡಿಸೆಂಬರ್ ಇಪ್ಪತ್ತಕ್ಕೆ."),
     br("gopura",8000,10500,"Vertical wide shot of a tall carved South Indian temple tower (gopura) at dawn, rows of small oil lamps along the temple wall, marigold garlands","Mist drifts; the lamps flicker; birds fly past the tower."),
     sh("door",10500,15000,A("gestures gently with one open hand"),"ಆ ದಿನ ವಿಷ್ಣು ದೇವಸ್ಥಾನಗಳಲ್ಲಿ ವೈಕುಂಠ ದ್ವಾರ ತೆಗೀತಾರೆ.")])
C['v2']=dict(t="Vaikuntha Ekadashi 2 - The Vaikuntha Door",spk="Partha shot 1; Ajji shots 2 and 4",
 obj="Partha asks what the Vaikuntha door is; Ajji says it is the temple's north door, opened for Vaikuntha Ekadashi; picture of a carved temple door opening with light; Ajji says the belief is that passing through it leads to Vaikuntha.",
 sb=[sh("q",0,2500,P("tilts his head curiously"),"ವೈಕುಂಠ ದ್ವಾರ ಅಂದ್ರೆ?"),
     sh("a",2500,8000,A("points to the north with a gentle smile"),"ದೇವಸ್ಥಾನದ ಉತ್ತರ ಬಾಗಿಲು. ಇದನ್ನ ವೈಕುಂಠ ಏಕಾದಶಿಗೆ ತೆಗೀತಾರೆ."),
     br("dwara",8000,11000,"Vertical shot of a tall carved wooden temple doorway with brass bells and flower garlands, at dawn","The big doors slowly swing open and warm golden light streams out; flower petals drift."),
     sh("belief",11000,15000,A("places her palm on her heart"),"ಆ ಬಾಗಿಲಲ್ಲಿ ಹೋದ್ರೆ ವೈಕುಂಠ ಸಿಗುತ್ತೆ ಅಂತ ನಂಬಿಕೆ.")])
C['v3']=dict(t="Vaikuntha Ekadashi 3 - What We Do",spk="Partha shot 1; Ajji shots 2 and 4",
 obj="Partha asks what we should do; Ajji says wake early, bathe and go to the temple; picture of temple steps with rows of lamps and rangoli at dawn; Ajji says elders fast and stay awake at night singing bhajans.",
 sb=[sh("q",0,2500,P("leans forward"),"ನಾವು ಏನು ಮಾಡ್ಬೇಕು ಅಜ್ಜಿ?"),
     sh("a",2500,7500,A("counts gently on her fingers"),"ಬೆಳಿಗ್ಗೆ ಬೇಗ ಎದ್ದು, ಸ್ನಾನ ಮಾಡಿ, ದೇವಸ್ಥಾನಕ್ಕೆ ಹೋಗ್ಬೇಕು."),
     br("steps",7500,10000,"Vertical shot of stone temple steps at dawn lined with rows of small clay oil lamps and a colourful rangoli","The lamps glow and flicker; mist rises."),
     sh("fast",10000,15000,A("nods slowly"),"ದೊಡ್ಡೋರು ಉಪವಾಸ ಮಾಡಿ, ರಾತ್ರಿ ಭಜನೆ ಮಾಡ್ತಾ ಜಾಗರಣೆ ಮಾಡ್ತಾರೆ.")])
C['v4']=dict(t="Vaikuntha Ekadashi 4 - Wishes",spk="Partha shots 1 and 4; Ajji shot 2",
 obj="Partha says he will come to the temple with Ajji; Ajji says yes, children need not fast, saying God's name is enough; both fold hands; Partha wishes everyone a happy Vaikuntha Ekadashi and asks viewers to like, share and subscribe; both wave.",
 sb=[sh("go",0,3000,P("claps his hands happily"),"ನಾನೂ ನಿನ್ ಜೊತೆ ದೇವಸ್ಥಾನಕ್ಕೆ ಬರ್ತೀನಿ!"),
     sh("ok",3000,7500,A("strokes Partha's head lovingly"),"ಆಯ್ತು ಮರಿ. ಮಕ್ಕಳು ಉಪವಾಸ ಮಾಡ್ಬೇಕಿಲ್ಲ, ದೇವರ ಹೆಸರು ಹೇಳಿದ್ರೆ ಸಾಕು."),
     sh("pray",7500,9500,"Ajji and Partha fold their hands in prayer towards the lamp and close their eyes; nobody speaks.",""),
     sh("cta",9500,15000,"Partha opens his eyes, smiles at the camera and speaks in his small child voice; then both wave at the camera.","ವೈಕುಂಠ ಏಕಾದಶಿ ಶುಭಾಶಯಗಳು! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",it="Call to action.")])
k=sys.argv[1];c=C[k];s=copy.deepcopy(T)
s['brief']['objective']=c['obj'];s['storyboard']=c['sb']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha on the front veranda of their village house at dawn in Dhanurmasa, talking about Vaikuntha Ekadashi; picture shots show only temples, doors and lamps."
s['brief']['verified_claims']=["Vaikuntha Ekadashi falls in Dhanurmasa; in 2026 it is on 20 December.","On Vaikuntha Ekadashi the north door (Vaikuntha dwara) of Vishnu temples is opened; devotees believe passing through it leads to Vaikuntha.","Devotees bathe early, visit the temple, fast and keep a night vigil with bhajans."]
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='v4' else "none"
s['visual_direction']['concept']="Dhanurmasa dawn story time: after drawing the rangoli and lighting a lamp, Ajji sits with Partha on the veranda step and explains Vaikuntha Ekadashi to Partha, with gentle storybook temple pictures."
s['visual_direction']['setting']="Front courtyard of an old tiled-roof village house near Malavalli, Mandya at dawn: red-oxide veranda step with wooden pillars, a mango-leaf toran over the door, a swept yard with a fresh white-and-coloured rangoli and one small lit clay lamp on it, a tulasi katte, light mist; no pictures, idols or writing."
s['visual_direction']['look']="Soft rounded 3D animated storybook style matching the reference; soft blue-gold dawn light with a warm lamp glow; picture shots in soft golden haze; vertical 9:16, bottom fifth kept simple for titles."
s['audio']['voice_direction']=f"Two voices: Ajji is a 70-year-old grandmother, low warm voice; Partha is a 5-year-old boy, high bright voice. {c['spk']}. Slow, very clear everyday Mandya Kannada; full vowels, held double consonants."
s['audio']['music']="Soft original devotional-feel instrumental, gentle flute and veena, kept low under speech; no singing."
s['audio']['ambience']="Dawn birds, a distant temple bell, a soft breeze."
s['constraints']=["Ajji's face matches the reference image exactly in every frame: uncovered eyes, no spectacles of any kind ever.",
 "Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji. Picture shots have no people.",
 "The only lamp stays on the rangoli on the ground a few steps away; nobody holds it and Partha never goes near it.",
 "No deities, idols, statues or pictures of gods anywhere; temples are shown only from outside, doors and lamps.",
 "Each line is spoken only by the character the action names, in that character's own voice: grandmother low and elderly, boy high and childlike.",
 "Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere.",
 "No food anywhere in the frame."]
s['visual_direction']['continuity']=s['visual_direction']['continuity'].replace(', bare eyes with NO glasses',', bare eyes')
s['reference_images'][0]['preserve_details']=["Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face, uncovered eyes exactly as in this image","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"]
s['assumptions']=["Explains popular devotional tradition in simple words; picture shots are artistic storybook depictions."]
for x in s['storyboard']:
    assert len(x['framing'])<=350 and len(x['action'])<=600,(x['id'],len(x['framing']),len(x['action']))
    w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(x['id'],w)
assert s['storyboard'][-1]['end_ms']==15000 and len(s['audio']['voice_direction'])<=300
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=False)
print(k,'ok',len(json.dumps(s)))
