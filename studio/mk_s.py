import json,copy,sys
T=json.load(open('spec_t5.json'))
EV="Saturday evening inside an old village house, warm glow of small sesame-oil lamps, dark blue dusk at the window."
def two(where): return f"Vertical medium two-shot of exactly two people, the one grandmother Ajji and the one boy Partha together {where}, both facing camera; no other person."
HOME="sitting together on a mat before a small home puja shelf with lit clay sesame-oil lamps"
def A(i,a,b,ac,dl,it="Story beat."): return dict(id=i,start_ms=a,end_ms=b,intention=it,framing=two(HOME),action="Ajji, the old grandmother, "+ac+" and speaks in her low elderly voice; Partha listens silently.",camera_movement="Slow push-in.",lighting=EV,reference_ids=["duo","partha"],dialogue=dl,transition="cut")
def P(i,a,b,ac,dl,it="Reaction."): return dict(id=i,start_ms=a,end_ms=b,intention=it,framing=two(HOME),action="Partha, the little boy, "+ac+" and speaks in his small child voice; Ajji is silent.",camera_movement="Slow push-in.",lighting=EV,reference_ids=["duo","partha"],dialogue=dl,transition="cut")
def B(i,a,b,fr,ac,lt): return dict(id=i,start_ms=a,end_ms=b,intention="Story picture.",framing="Vertical "+fr+"; no people at all.",action=ac,camera_movement="Slow push-in.",lighting=lt,reference_ids=[],dialogue="",transition="cut")
C={}
C['s0']=dict(t="Shani Mahatme 1 - Why Fear Shani",sp="Partha only shot 1; Ajji only shots 2 and 3",sb=[
 P("q",0,3500,"looks up at the lamps with big worried eyes","ಅಜ್ಜಿ, ಶನಿ ದೇವ್ರು ಅಂದ್ರೆ ಎಲ್ರೂ ಯಾಕೆ ಹೆದರ್ತಾರೆ?","Hook question."),
 A("a",3500,9000,"smiles and pulls Partha close","ದೊಡ್ಡ ರಾಜನಿಗೂ ಏಳೂವರೆ ವರ್ಷ ಕಷ್ಟ ಕೊಟ್ಟ ಕಥೆ ಹೇಳ್ತೀನಿ, ಕೇಳು."),
 A("b",9000,15000,"raises her hand like a storyteller","ಉಜ್ಜಯಿನಿ ರಾಜ ವಿಕ್ರಮಾದಿತ್ಯ. ನವಗ್ರಹಗಳು ನಮ್ಮಲ್ಲಿ ಯಾರು ದೊಡ್ಡೋರು ಅಂತ ಅವನ್ನ ಕೇಳಿದ್ವು.")])
C['s1']=dict(t="Shani Mahatme 2 - Iron Seat",sp="Ajji only shots 2 and 4; Partha only shot 3",sb=[
 B("thrones",0,2500,"wide shot of a grand palace hall with nine royal thrones in a row, the first gold, then silver and other metals, the last a plain black iron throne","Slow glide along the nine thrones ending on the black iron one.","Warm palace lamplight."),
 A("a",2500,9000,"counts on her fingers","ರಾಜ ಒಂಬತ್ತು ಲೋಹದ ಆಸನ ಇಟ್ಟ. ಶನಿಗೆ ಕೊನೇಲಿ ಕಬ್ಬಿಣದ ಆಸನ ಸಿಕ್ತು."),
 P("p",9000,11000,"covers his mouth with both hands","ಅಯ್ಯೋ! ಆಮೇಲೆ?"),
 A("b",11000,15000,"frowns playfully to show anger","ಶನಿಗೆ ಸಿಟ್ಟು ಬಂತು. ರಾಜನಿಗೆ ಏಳೂವರೆ ವರ್ಷ ಕಷ್ಟ ಶುರು!")])
C['s2']=dict(t="Shani Mahatme 3 - Horse and Swan",sp="Ajji only shots 1 and 3",sb=[
 A("a",0,5500,"sweeps her arm like a horse running far","ಒಬ್ಬ ಕುದುರೆ ವ್ಯಾಪಾರಿ ಕೊಟ್ಟ ಕುದುರೆ ರಾಜನ್ನ ದೂರದ ಕಾಡಿಗೆ ಹಾರಿಸ್ಕೊಂಡ್ಹೋಯ್ತು."),
 B("horse",5500,8000,"wide shot of a white horse with a royal red saddle galloping away into a dark misty forest, no rider","The horse races away and disappears among the trees.","Moonlight in the forest."),
 A("b",8000,15000,"widens her eyes in wonder","ಬೇರೆ ಊರಲ್ಲಿ, ಗೋಡೆ ಮೇಲಿದ್ದ ಹಂಸದ ಚಿತ್ರ ಮುತ್ತಿನ ಹಾರ ನುಂಗ್ತು. ರಾಜನ್ನ ಕಳ್ಳ ಅಂದ್ರು!")])
C['s3']=dict(t="Shani Mahatme 4 - Swan and Oil Mill",sp="Partha only shot 2; Ajji only shots 3 and 4",sb=[
 B("swan",0,2500,"close-up of a painted white swan on a palace wall beside a wooden peg holding a pearl necklace","The painted swan comes alive, stretches its neck and swallows the pearl necklace, then is still again.","Warm lamplight on the wall."),
 P("p",2500,5000,"gasps with wide eyes","ಚಿತ್ರ ಹಾರ ನುಂಗುತ್ತಾ ಅಜ್ಜಿ?!"),
 A("a",5000,10000,"nods sadly","ಅದೇ ಶನಿ ಆಟ! ಪಾಪ, ರಾಜನಿಗೆ ಕೈಕಾಲು ಕತ್ತರಿಸೋ ಶಿಕ್ಷೆ ಕೊಟ್ರು."),
 A("b",10000,15000,"moves her hand in a slow circle","ಆಮೇಲೆ ಒಬ್ಬ ಗಾಣಿಗರ ಮನೇಲಿ ಗಾಣದ ಎತ್ತು ಓಡಿಸ್ತಾ ಇದ್ದ.")])
C['s4']=dict(t="Shani Mahatme 5 - Deepaka Raga",sp="Ajji only shots 2 and 4",sb=[
 B("mill",0,2500,"medium shot of a traditional wooden oil mill (gaana) in a village yard at night, a white ox walking slowly in a circle turning it","The ox walks its circle and the wooden beam turns.","Night, one oil lamp glowing."),
 A("a",2500,8000,"cups a hand to her ear as if hearing a song","ಒಂದಿನ ರಾತ್ರಿ ದೀಪಕ ರಾಗ ಹಾಡಿದ. ಊರಿನ ದೀಪಗಳೆಲ್ಲಾ ತಾವೇ ಹತ್ಕೊಂಡ್ವು!"),
 B("lamps",8000,10000,"wide shot of a dark palace corridor lined with rows of brass oil lamps","The lamps light up one after another by themselves, flooding the corridor with golden light.","Darkness turning to warm golden lamplight."),
 A("b",10000,15000,"smiles warmly","ಆ ಹಾಡು ಕೇಳಿ ರಾಜಕುಮಾರಿ ಅವನನ್ನೇ ಮದುವೆ ಆದ್ಲು.")])
C['s5']=dict(t="Shani Mahatme 6 - Blessing and CTA",sp="Ajji only shots 1 and 2; Partha only shot 3",sb=[
 A("a",0,6000,"folds her hands in prayer, then opens them happily","ಏಳೂವರೆ ವರ್ಷ ಮುಗೀತು. ರಾಜ ಕೈಮುಗಿದ. ಶನಿ ಕೈಕಾಲು ವಾಪಸ್ ಕೊಟ್ಟ!"),
 A("b",6000,11500,"points to the lit sesame-oil lamp","ಅದಕ್ಕೇ ಶನಿವಾರ ಈ ಕಥೆ ಕೇಳಿ, ಎಳ್ಳೆಣ್ಣೆ ದೀಪ ಹಚ್ಚಿದ್ರೆ ಕಷ್ಟ ಕಮ್ಮಿ ಅಂತಾರೆ."),
 P("cta",11500,15000,"gives a thumbs up to camera while both then wave","ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Call to action.")])

C['p1a']=dict(t="Shani Mahatme Part 1a - Who is Shani",sp="Partha only shot 1; Ajji only shots 2 and 3",sb=[
 P("q",0,3500,"looks at the lamps with big worried eyes","ಅಜ್ಜಿ, ಶನಿ ದೇವ್ರು ಅಂದ್ರೆ ಎಲ್ರೂ ಯಾಕೆ ಹೆದರ್ತಾರೆ?","Hook question."),
 A("a",3500,9000,"smiles, shakes her head and pulls Partha close","ಹೆದರೋದು ಬೇಡ ಕಂದ. ಶನಿ, ಸೂರ್ಯ ದೇವ್ರು ಮತ್ತೆ ಛಾಯಾದೇವಿ ಮಗ."),
 A("b",9000,15000,"holds her palms out like balancing scales","ಅವ್ನು ನ್ಯಾಯ ಕೊಡೋ ದೇವ್ರು. ನಾವು ಮಾಡಿದ ಕೆಲಸಕ್ಕೆ ತಕ್ಕ ಫಲ ಕೊಡ್ತಾನೆ.")])
C['p1b']=dict(t="Shani Mahatme Part 1b - Crow and Sade Sati",sp="Ajji only shots 2 and 4; Partha only shot 3",sb=[
 B("crow",0,2000,"close-up of a black crow perched on a wooden window sill of a village house at dusk","The crow tilts its head and caws once.","Blue dusk with warm lamplight from inside."),
 A("a",2000,7000,"points towards the window and then moves her hand very slowly","ಅವ್ನ ವಾಹನ ಕಾಗೆ. ತುಂಬಾ ನಿಧಾನಕ್ಕೆ ನಡೀತಾನೆ, ಅದಕ್ಕೆ ಶನೈಶ್ಚರ ಅಂತಾರೆ."),
 P("p",7000,9500,"tilts his head curiously","ಏಳೂವರೆ ವರ್ಷ ಶನಿ ಅಂದ್ರೆ ಏನಜ್ಜಿ?"),
 A("b",9500,15000,"counts on her fingers","ನಮ್ ರಾಶಿ ಹತ್ರ ಶನಿ ಬಂದಾಗ ಏಳೂವರೆ ವರ್ಷ ಕಷ್ಟ ಅಂತಾರೆ. ಅದೇ ಸಾಡೇಸಾತಿ.")])
C['p1c']=dict(t="Shani Mahatme Part 1c - Saturday Lamp and Teaser",sp="Ajji only shots 1 and 2; Partha only shot 3",sb=[
 A("a",0,5500,"gently lights one more small clay sesame-oil lamp","ಅದಕ್ಕೆ ಶನಿವಾರ ಎಳ್ಳೆಣ್ಣೆ ದೀಪ ಹಚ್ಚಿ, ಶನಿ ಮಹಾತ್ಮೆ ಕಥೆ ಕೇಳ್ತಾರೆ."),
 A("b",5500,10500,"leans in with a mysterious smile","ರಾಜ ವಿಕ್ರಮಾದಿತ್ಯನಿಗೂ ಶನಿ ಕಾಟ ಬಂತು. ಆ ಕಥೆ ಮುಂದಿನ ಭಾಗದಲ್ಲಿ!"),
 P("cta",10500,15000,"turns to camera with a big smile and thumbs up, then both wave","ಮುಂದಿನ ಕಥೆಗೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Call to action.")])
k=sys.argv[1];c=C[k];s=copy.deepcopy(T)
s['blueprint']['selection_reason']="Animated grandmother-grandson storytelling with on-camera Kannada dialogue and short story pictures; no named template fits."
s['brief']['objective']=("Introduction to the Shani Mahatme series: on a Saturday evening Ajji tells Partha who Shani is: " if k.startswith('p1') else "Ajji tells Partha the Shani Mahatme story of King Vikramaditya on a Saturday evening: ")+c['t']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha at home; the traditional Shani Mahatme folk story is told in words, with short object-only story pictures."
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k in ('s5','p1c') else "none"
s['output']['duration_seconds']=15
s['storyboard']=c['sb']
s['visual_direction']={"concept":"A cosy Saturday-evening storytelling: grandmother tells the Shani Mahatme story by lamplight while her grandson reacts; short magical story pictures without people illustrate it.","setting":"Old village house near Malavalli, Mandya: red-oxide floor, woven mat, small home puja shelf with clay sesame-oil lamps; story pictures show an old Indian palace, forest and village oil mill.","look":"Soft rounded 3D animated storybook style matching the reference; warm lamplight against blue dusk; vertical 9:16, bottom fifth kept simple for titles.","continuity":"Exactly one Ajji and exactly one Partha, together in every people shot, never duplicated, no third person. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."}
s['reference_images']=[r for r in s['reference_images'] if r['id'] in ('duo','partha')]
s['audio']['voice_direction']=f"Two voices: Ajji is a 70-year-old grandmother, low warm storytelling voice; Partha is a 5-year-old boy, high bright voice. {c['sp']}. Story pictures are silent. Slow, very clear everyday Mandya Kannada."
s['audio']['ambience']="Quiet evening village: crickets, soft lamp flicker; gentle magical shimmer in story pictures."
s['audio']['music']="Light original South Indian instrumental, soft flute and gentle veena, slow, always under the voices."
s['constraints']=["Exactly one Ajji and exactly one Partha appear together in every people shot; never a duplicate of either, no other people; story pictures contain no people at all.",
 "Each line is spoken only by the character the action names, in that character's own voice: grandmother low and elderly, boy high and childlike.",
 "No deity figures, idols or pictures of gods anywhere.","Partha never touches the lamp flames.",
 "Speech must be the exact Kannada lines, clear and conversational.","No captions, subtitles, titles, signs, logos or lettering anywhere.",
 "Each spoken line is spoken entirely within its own shot.","No food anywhere in the frame.","Nothing violent or scary is shown."]
s['assumptions']=["The traditional Shani Mahatme folk story of King Vikramaditya is retold simply in words; visuals are original."]
for x in s['storyboard']:
    assert len(x['framing'])<=350,(x['id'],len(x['framing']))
    w=len(x['dialogue'].split());d=(x['end_ms']-x['start_ms'])/1000
    assert w<=3*d,(x['id'],w,d)
assert len(s['audio']['voice_direction'])<=300
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=True)
print(k,'ok')
