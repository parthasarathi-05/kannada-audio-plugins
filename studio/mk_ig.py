import json
TWO="Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT on the pillared front veranda of their village house (same place as the scene reference), bright morning; only these two people; shallow depth of field, background softly blurred."
FACE=" Ajji's face is exactly like the reference image, with nothing at all on her face."
LIGHT="Bright soft morning sunlight from the right, warm and cheerful."
OLD="Warm golden nostalgic storybook light, soft haze, old-village memory look."
PH=" Partha holds a plain black smartphone with a dark blank screen."
def shot(i,s,e,intent,fr,act,dlg,refs=("duo","partha","scene"),light=LIGHT,cam="Slow push-in."):
    return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement=cam,lighting=light,reference_ids=list(refs),dialogue=dlg,transition="cut")
def two(i,s,e,intent,act,dlg):return shot(i,s,e,intent,TWO,act+FACE,dlg)
def mem(i,s,e,intent,fr,act,dlg):return shot(i,s,e,intent,fr,act+" The grandmother narrates off-screen in her low elderly voice.",dlg,refs=(),light=OLD)
def spec(obj,dur,board,vd):
    return {"schema_version":1,"blueprint":{"id":"generic","selection_reason":"Animated grandmother-grandson family comedy with on-camera Kannada dialogue; no named template fits."},
    "brief":{"objective":"Comedy: Partha asks Ajji whether Instagram existed when she was small; Ajji explains the village version of likes and followers: "+obj,"audience":"Kannada-speaking families from Mandya and Mysuru on Instagram and YouTube.","placement":"Instagram Reels and YouTube Shorts, vertical, sound on.","subject":"Fictional cartoon characters Gowri Ajji and her grandson Partha at their village home near Malavalli, Mandya; memory shots show an old Mandya village.","verified_claims":[],"call_to_action":"Like, share and subscribe, spoken by Partha."},
    "output":{"engine":"h3max","aspect_ratio":"9:16","duration_seconds":dur,"resolution":"768p"},
    "visual_direction":{"concept":"Light family comedy: a phone-loving boy learns that his grandmother's village had its own 'Instagram': the gossip platform under the tree, neighbours' praise as likes and village kids as followers.","setting":"The pillared front veranda of an old tiled-roof village house near Malavalli, Mandya, exactly as in the scene reference, paddy fields and coconut palms behind; memory shots show an old Mandya village lane, a stone platform under a big tree and a village well; no rangoli, garlands, lamps, fire, idols, pictures or writing.","look":"Soft rounded 3D animated storybook style matching the references; bright cheerful colours; expressive comedy faces with natural lip-sync, eye movement and hand gestures; memory shots in warm golden haze; vertical 9:16, bottom fifth kept simple for titles.","continuity":"Exactly one Ajji and exactly one Partha in every people shot, never duplicated. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes, no spectacles. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."},
    "storyboard":board,
    "reference_images":[
     {"id":"duo","role":"presenter","subject_kind":"fictional","description":"Cartoon reference of Gowri Ajji and little Partha.","preserve_details":["Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face, no spectacles, exactly as in this image","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"],"source":{"kind":"canva_asset","asset_id":"MAHcOmtCGwg"}},
     {"id":"partha","role":"detail","subject_kind":"fictional","description":"Face reference for little Partha, about five years old.","preserve_details":["Short black hair, round cheerful face, big dark eyes","LIGHT BLUE half-sleeve shirt and navy shorts, never yellow"],"source":{"kind":"canva_asset","asset_id":"MAHcOv8ohoY"}},
     {"id":"scene","role":"scene","subject_kind":"fictional","description":"The pillared front veranda of the village house where the two-shots take place.","preserve_details":["Wooden pillars, tiled roof edge, red-oxide floor","Paddy fields and coconut palms behind"],"source":{"kind":"canva_asset","asset_id":"MAHeu-g6eQE"}}],
    "audio":{"mode":"on-camera","language":"Kannada","accent":"Pure native Kannada of Mandya and Mysuru villages; no Hindi or North Indian accent at all","voice_direction":vd,"music":"Light playful original comedy music: pizzicato strings, soft marimba and a little flute, kept low under speech; no singing.","ambience":"Village morning birds, a soft breeze; gentle cartoon comedy effects on reactions (a soft boing, a small giggle); no whoosh."},
    "constraints":["Ajji never wears spectacles, glasses, frames or lenses in any frame; her face is bare exactly as in the reference image.","Only ONE boy exists: Partha appears exactly once in two-shots; never a second boy, twin or copy. Exactly one Ajji.","No fire, flame, lamp or stove anywhere.","No deities, idols, stone carvings, statues or pictures of gods anywhere.","The phone screen is always dark and blank; no app logos or text.","Only the grandmother and the boy speak; memory-shot people never speak. Grandmother low, soft and elderly; boy a natural five-year-old.","Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.","No captions, subtitles, titles, signs, logos or lettering anywhere."],
    "assumptions":["A light fictional family comedy about old village life; memory shots are artistic storybook depictions."]}
AJ="Only two voices. Ajji: natural, affectionate 70-year-old grandmother, warm mature female voice, low and soft, never squeaky. Partha: natural five-year-old boy, clear, not shrill. Ajji speaks slowly and calmly. Unhurried Mandya Kannada. "
S={}
S['op1']=spec("opening question",8,[
 two("a",0,3000,"Hook question.","Partha, the little boy, holds up the phone curiously and speaks in his small child voice; Ajji looks at him, amused."+PH,"ಅಜ್ಜಿ, ನೀನು ಚಿಕ್ಕವಳಿದ್ದಾಗ ಇನ್‌ಸ್ಟಾಗ್ರಾಮ್ ಇತ್ತಾ?"),
 two("b",3000,6000,"Amused answer.","Ajji, the grandmother, chuckles softly, shakes her head and speaks in her low calm elderly voice; Partha is silent.","ಇನ್‌ಸ್ಟಾಗ್ರಾಮಾ? ಕೇಳು ಕಂದಾ!"),
 two("c",6000,8000,"Eager.","Partha, the little boy, sits down close to Ajji and speaks in his small child voice; Ajji is silent.","ಹೇಳು ಹೇಳು ಅಜ್ಜಿ!")],AJ+"Partha shot 1, Ajji shot 2, Partha shot 3.")
S['p1']=spec("the village platform",15,[
 two("a",0,5000,"The reveal.","Ajji, the grandmother, smiles proudly and raises a finger as she speaks in her low calm elderly voice; Partha listens with wide eyes.","ನಮ್ಮ ಕಾಲದಲ್ಲಿ ಊರಿನ ಅರಳಿಕಟ್ಟೆನೇ ನಮ್ಮ ಇನ್‌ಸ್ಟಾಗ್ರಾಮ್!"),
 mem("b",5000,10000,"Memory.","Vertical wide shot of an old Mandya village: a round stone platform under a huge tree where a few village women and men sit chatting and laughing, a bullock cart passing; no children, no idols.","The villagers lean in, whisper news to each other and laugh.","ಯಾರ ಮನೇಲಿ ಏನಾಯ್ತು, ಅಲ್ಲೇ ಎಲ್ಲಾ ಸುದ್ದಿ ಗೊತ್ತಾಗ್ತಿತ್ತು!"),
 two("c",10000,15000,"Curious.","Partha, the little boy, scratches his head, puzzled, and speaks in his small child voice; Ajji is silent and smiles.","ಹಾಗಾದ್ರೆ ಲೈಕ್ ಹೇಗೆ ಕೊಡ್ತಿದ್ರಿ?")],AJ+"Ajji shot 1, Ajji off-screen shot 2, Partha shot 3.")
S['p2']=spec("likes and followers",15,[
 two("a",0,6000,"Likes.","Ajji, the grandmother, gives a thumbs up with a cheeky smile and speaks in her low calm elderly voice; Partha listens.","ಚೆನ್ನಾಗಿ ಅಡುಗೆ ಮಾಡಿದ್ರೆ ಅಕ್ಕಪಕ್ಕದವರು ಭೇಷ್ ಅಂತಿದ್ರು, ಅದೇ ಲೈಕ್!"),
 two("b",6000,9500,"Followers?","Partha, the little boy, leans forward with big curious eyes and speaks in his small child voice; Ajji is silent.","ಮತ್ತೆ ಫಾಲೋವರ್ಸ್ ಯಾರು ಅಜ್ಜಿ?"),
 two("c",9500,15000,"Punchline after a pause.","Ajji pauses for a second with a mischievous grin, then speaks in her low calm elderly voice; Partha bursts into giggles.","ನೀರು ತರೋಕೆ ಹೋದ್ರೆ, ಊರಿನ ಮಕ್ಕಳೆಲ್ಲಾ ಹಿಂದೆನೇ ಬರ್ತಿದ್ರು!")],AJ+"Ajji shot 1, Partha shot 2, Ajji shot 3 after a short pause.")
S['p3']=spec("the twist",15,[
 two("a",0,5000,"Big idea.","Partha, the little boy, jumps up excitedly holding the phone and speaks in his small child voice; Ajji is silent."+PH,"ಅಜ್ಜಿ, ಬಾ! ನಿನಗೂ ಒಂದು ಇನ್‌ಸ್ಟಾಗ್ರಾಮ್ ಪೇಜ್ ಮಾಡೋಣ!"),
 two("b",5000,9000,"Twist after a pause.","Ajji pauses, then laughs softly, taps Partha's nose and speaks in her low calm elderly voice; Partha blinks."+PH,"ಅಯ್ಯೋ ಕಂದಾ, ನಮ್ಮದು ಆಗ್ಲೇ ಇದೆಯಲ್ಲಾ!"),
 two("c",9000,15000,"Realisation.","Partha, the little boy, slaps his forehead, laughs and speaks in his small child voice; then both laugh together."+PH,"ಹೌದಲ್ವಾ! ಪಾರ್ಥ ವಿತ್ ಗೌರೀಸ್ ಕಿಚನ್!")],AJ+"Partha shot 1, Ajji shot 2, Partha shot 3.")
S['end1']=spec("ending",14,[
 two("a",0,4500,"Lesson.","Ajji, the grandmother, holds Partha's hand and speaks warmly in her low calm elderly voice; Partha listens.","ಕಾಲ ಬದಲಾದ್ರೂ, ಪ್ರೀತಿ ಮಾತ್ರ ಅದೇ ಕಂದಾ."),
 two("b",4500,9000,"Ask viewers.","Ajji looks at the camera with a warm smile and speaks in her low calm elderly voice; Partha is silent.","ಮಕ್ಕಳೇ, ನಿಮ್ಮ ಅಜ್ಜಿ ಕಾಲದ ಕಥೆ ಕಮೆಂಟ್ ಮಾಡಿ!"),
 two("c",9000,11500,"Follow.","Partha, the little boy, points at the camera and speaks in his small child voice; Ajji is silent.","ಇಷ್ಟ ಆದ್ರೆ ನಮ್ಮ ಪೇಜ್ ಫಾಲೋ ಮಾಡಿ!"),
 two("d",11500,14000,"Call to action.","Partha, the little boy, waves happily and speaks in his small child voice; Ajji waves too, silent.","ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!")],AJ+"Ajji shots 1-2, Partha shots 3-4.")
for k,v in S.items():
    assert len(v['audio']['voice_direction'])<=300,k
    for x in v['storyboard']:
        assert len(x['framing'])<=350,(k,x['id'],len(x['framing']))
        w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(k,x['id'],w)
    json.dump(v,open(f'spec_ig_{k}.json','w'))
print(list(S))
