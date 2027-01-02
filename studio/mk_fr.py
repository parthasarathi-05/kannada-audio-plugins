import json
TWO="Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, sitting together on the pillared front veranda of their village house (same place as the scene reference), warm late afternoon; only these two people; shallow depth of field, background softly blurred."
FACE=" Ajji's face is exactly like the reference image, with nothing at all on her face."
LIGHT="Warm golden late-afternoon sunlight from the right, soft and magical."
OLD="Warm golden storybook light, soft light rays and gentle haze, a magical folk-tale look."
BOYS=" Ranga wears a white shirt and khaki shorts; Seena wears a green shirt and brown shorts; both are about eight, thin village boys, different from Partha."
def shot(i,s,e,intent,fr,act,dlg,refs=("duo","partha","scene"),light=LIGHT,cam="Slow push-in."):
    return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement=cam,lighting=light,reference_ids=list(refs),dialogue=dlg,transition="cut")
def two(i,s,e,intent,act,dlg):return shot(i,s,e,intent,TWO,act+FACE,dlg)
def story(i,s,e,intent,fr,act,dlg,who=BOYS):return shot(i,s,e,intent,"Vertical storybook shot in soft rounded 3D animation: "+fr,act+who+" Nobody on screen speaks; the grandmother narrates off-screen in her low elderly voice.",dlg,refs=(),light=OLD)
REFS=[
 {"id":"duo","role":"presenter","subject_kind":"fictional","description":"Cartoon reference of Gowri Ajji and little Partha.","preserve_details":["Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face, no spectacles, exactly as in this image","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"],"source":{"kind":"canva_asset","asset_id":"MAHcOmtCGwg"}},
 {"id":"partha","role":"detail","subject_kind":"fictional","description":"Face reference for little Partha, about five years old.","preserve_details":["Short black hair, round cheerful face, big dark eyes","LIGHT BLUE half-sleeve shirt and navy shorts, never yellow"],"source":{"kind":"canva_asset","asset_id":"MAHcOv8ohoY"}},
 {"id":"scene","role":"scene","subject_kind":"fictional","description":"The pillared front veranda of the village house where the two-shots take place.","preserve_details":["Wooden pillars, tiled roof edge, red-oxide floor","Paddy fields and coconut palms behind"],"source":{"kind":"canva_asset","asset_id":"MAHeu-g6eQE"}}]
def spec(obj,dur,board,vd,mode="on-camera"):
    refs=REFS if any(x['reference_ids'] for x in board) else []
    cons=["Ajji never wears spectacles, glasses, frames or lenses in any frame; her face is bare exactly as in the reference image.","In veranda shots only Ajji and ONE Partha appear; never a second Partha, twin or copy.","Story shots show Ranga and Seena (and in the last story shot, the same two as grown men); they never speak and never look like Partha.","No fire, flame, lamp or stove anywhere.","No deities, idols, stone carvings, statues or pictures of gods anywhere.","No blood or injury close-ups; the thorn prick is shown only as a wince.","Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.","No captions, subtitles, titles, signs, logos or lettering anywhere, not even on the shop."]
    cons.append("Only the grandmother and Partha speak. Grandmother low, soft and elderly; Partha a natural five-year-old." if mode=="on-camera" else "Only the grandmother's voice is heard; no other voices.")
    return {"schema_version":1,"blueprint":{"id":"generic","selection_reason":"Animated grandmother tells a moral story to her grandson, with storybook scenes and Kannada narration; no named template fits."},
    "brief":{"objective":"Story about true friendship: Gowri Ajji tells Partha an original village story of two friends, Ranga and Seena: "+obj,"audience":"Kannada-speaking families from Mandya and Mysuru on Instagram and YouTube.","placement":"Instagram Reels and YouTube Shorts, vertical, sound on.","subject":"Fictional cartoon characters Gowri Ajji and her grandson Partha at their village home near Malavalli, Mandya; story scenes show two fictional village boys in an old Mandya village.","verified_claims":[],"call_to_action":"Like, share and subscribe, spoken by Partha."},
    "output":{"engine":"h3max","aspect_ratio":"9:16","duration_seconds":dur,"resolution":"768p"},
    "visual_direction":{"concept":"A warm moral story: a boy gives his own sandals to his friend whose foot was hurt by a thorn; years later the friend opens a sandal shop and gives his very first pair to him.","setting":"The pillared front veranda of an old tiled-roof village house near Malavalli, Mandya, exactly as in the scene reference; story scenes in an old Mandya village: a mud path through paddy fields, a small village school, a simple village sandal shop; no idols, pictures or writing.","look":"Soft rounded 3D animated storybook style matching the references; warm golden light, soft rays and dust sparkles in story scenes; vertical 9:16, bottom fifth kept simple for titles.","continuity":"Veranda: exactly one Ajji and one Partha; Ajji maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes, no spectacles; Partha LIGHT BLUE half-sleeve shirt, navy shorts. Story: Ranga white shirt and khaki shorts, Seena green shirt and brown shorts."},
    "storyboard":board,"reference_images":refs,
    "audio":{"mode":mode,"language":"Kannada","accent":"Pure native Kannada of Mandya and Mysuru villages; no Hindi or North Indian accent at all","voice_direction":vd,"music":"Soft, warm original storytelling music: gentle flute and veena with light strings, kept low under speech; no singing.","ambience":"Village birds, a soft breeze, footsteps on a mud path where it fits; no whoosh."},
    "constraints":cons,"assumptions":["An original fictional village story with a simple moral; story scenes are artistic storybook depictions."]}
AJ="Only two voices. Ajji: natural, affectionate 70-year-old grandmother, warm mature female voice, low and soft, never squeaky. Partha: natural five-year-old boy, clear, not shrill. Ajji speaks slowly and calmly. Unhurried Mandya Kannada. "
VO="One voice only: a natural, affectionate 70-year-old Kannada grandmother telling a story, warm mature female voice, low and soft, never squeaky. She speaks slowly and calmly in unhurried Mandya Kannada."
S={}
S['op1']=spec("opening",8,[
 two("a",0,3000,"Hook.","Partha, the little boy, sits close to Ajji and speaks eagerly in his small child voice; Ajji smiles, silent.","ಅಜ್ಜಿ, ಇವತ್ತು ಯಾವ ಕಥೆ ಹೇಳ್ತೀಯಾ?"),
 two("b",3000,6000,"Topic.","Ajji, the grandmother, puts an arm around Partha and speaks in her low calm elderly voice; Partha is silent.","ಇವತ್ತು ನಿಜವಾದ ಸ್ನೇಹದ ಕಥೆ ಕಂದಾ!"),
 two("c",6000,8000,"Ready.","Partha, the little boy, nods happily and speaks in his small child voice; Ajji is silent.","ಹಾಗಾದ್ರೆ ಶುರು ಮಾಡು ಅಜ್ಜಿ!")],AJ+"Partha shot 1, Ajji shot 2, Partha shot 3.")
S['p1']=spec("the two friends and the thorn",15,[
 story("a",0,5000,"Meet the friends.","two village boys walking to school together on a mud path through green paddy fields, slates in hand, laughing","Ranga and Seena walk side by side, arms over each other's shoulders.","ನಮ್ಮೂರಲ್ಲಿ ರಂಗ, ಸೀನ ಅಂತ ಇಬ್ಬರು ಗೆಳೆಯರು ಇದ್ರು."),
 story("b",5000,10000,"Trouble.","on the mud path, a broken old rubber sandal strap; Seena sits down and holds his bare foot, wincing","Seena's sandal strap snaps, he steps on a thorn and sits down holding his foot; Ranga bends to help.","ಒಂದಿನ ಸೀನನ ಚಪ್ಪಲಿ ಕಿತ್ತುಹೋಯ್ತು, ಕಾಲಿಗೆ ಮುಳ್ಳು ಚುಚ್ಚಿತು."),
 two("c",10000,15000,"Worry.","Partha, the little boy, puts his hands on his cheeks, worried, and speaks in his small child voice; Ajji is silent.","ಅಯ್ಯೋ! ಆಮೇಲೆ ಏನಾಯ್ತು ಅಜ್ಜಿ?")],AJ+"Ajji off-screen shots 1-2, Partha shot 3.")
S['p2']=spec("the gift of sandals",15,[
 story("a",0,5000,"Sacrifice.","on the mud path, Ranga slips off his own sandals and places them in front of Seena","Ranga gives his sandals to Seena and walks on barefoot with a smile.","ರಂಗ ತನ್ನ ಚಪ್ಪಲಿ ಸೀನನಿಗೆ ಕೊಟ್ಟು, ಬರಿಗಾಲಲ್ಲಿ ನಡೆದ."),
 story("b",5000,10000,"Question.","the two boys walking on, Seena in Ranga's sandals looking at Ranga's bare feet with concern","Seena looks down at Ranga's bare feet, worried; Ranga keeps smiling.","ನಿನಗೆ ನೋವಾಗಲ್ವಾ ಅಂತ ಸೀನ ಕೇಳಿದ್ರೆ, ರಂಗ ನಕ್ಕ."),
 story("c",10000,15000,"Answer.","close two-shot of the two boys on the path, Ranga with an arm around Seena's shoulder, golden sun behind","Ranga puts his arm around Seena and both laugh.","ನಿನ್ನ ನೋವು ನನ್ನ ನೋವು ಅಂದ!")],VO,mode="voice-over")
S['p3']=spec("years later",15,[
 story("a",0,5000,"Time passes.","years later: a small simple village sandal shop with rows of leather sandals; grown-up Seena, a young man in a green shirt, arranges sandals","Grown-up Seena smiles as he arranges sandals in his new shop.","ವರ್ಷಗಳು ಕಳೆದ್ವು. ಸೀನ ದೊಡ್ಡವನಾಗಿ ಚಪ್ಪಲಿ ಅಂಗಡಿ ಇಟ್ಟ.",who=" Grown-up Seena wears a green shirt; grown-up Ranga wears a white shirt; both young village men."),
 story("b",5000,10000,"Payoff.","in the shop, grown-up Seena hands a new pair of sandals to grown-up Ranga, then they hug","Seena gives Ranga the first pair of sandals and they hug warmly.","ಮೊದಲ ಜೋಡಿ ಚಪ್ಪಲಿ ಯಾರಿಗೆ ಗೊತ್ತಾ? ರಂಗನಿಗೇ!",who=" Grown-up Seena wears a green shirt; grown-up Ranga wears a white shirt; both young village men."),
 two("c",10000,15000,"Promise.","Partha, the little boy, smiles, puts his hand on his heart and speaks in his small child voice; Ajji is silent.","ಅಜ್ಜಿ, ನಾನೂ ನನ್ನ ಗೆಳೆಯನಿಗೆ ಹಾಗೇ ಇರ್ತೀನಿ!")],AJ+"Ajji off-screen shots 1-2, Partha shot 3.")
S['end1']=spec("ending",14,[
 two("a",0,4500,"Lesson.","Ajji, the grandmother, holds Partha's hand and speaks warmly in her low elderly voice; Partha listens.","ಕಷ್ಟದಲ್ಲಿ ಕೈ ಹಿಡಿಯೋನೇ ನಿಜವಾದ ಗೆಳೆಯ ಕಂದಾ."),
 two("b",4500,9000,"Ask.","Ajji looks at the camera with a warm smile and speaks in her low elderly voice; Partha is silent.","ಮಕ್ಕಳೇ, ನಿಮ್ಮ ಬೆಸ್ಟ್ ಫ್ರೆಂಡ್‌ಗೆ ಈ ಕಥೆ ಶೇರ್ ಮಾಡಿ!"),
 two("c",9000,11500,"Follow.","Partha, the little boy, points at the camera and speaks in his small calm child voice; Ajji is silent.","ಇಷ್ಟ ಆದ್ರೆ ನಮ್ಮ ಪೇಜ್ ಫಾಲೋ ಮಾಡಿ!"),
 two("d",11500,14000,"Call to action.","Partha, the little boy, waves happily and speaks in his small calm child voice; Ajji waves too, silent.","ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!")],AJ+"Ajji shots 1-2, Partha shots 3-4.")
for k,v in S.items():
    assert len(v['audio']['voice_direction'])<=300,k
    for x in v['storyboard']:
        assert len(x['framing'])<=350,(k,x['id'],len(x['framing']))
        assert len(x['action'])<=600,(k,x['id'])
        w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(k,x['id'],w)
    json.dump(v,open(f'spec_fr_{k}.json','w'))
print(list(S))
