import json
TWO="Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, sitting together on the pillared front veranda of their village house (same place as the scene reference), a steel plate of golden bondas on the floor between them; only these two people; shallow depth of field."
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
BODY="Vertical shot in soft rounded cute 3D animation inside a child-friendly cartoon human body: "
BONDA=" The cute bonda character: a round golden fried lentil fritter with big round eyes, small eyebrows and tiny arms, glistening with oil; cute and funny, never gross or scary."
def body(i,s,e,intent,fr,act,dlg):return shot(i,s,e,intent,BODY+fr,act+" Nobody on screen speaks; the grandmother narrates off-screen in her low elderly voice.",dlg,refs=(),light="Warm soft pink-orange glow inside the body, gentle rim light, clean and cute, no blood, no gore.")
FOOD="Vertical photorealistic food shot, real food with true colours and real texture in natural daylight, real steel plates and clay bowls on a wooden floor mat: "
def food(i,s,e,intent,fr,act,dlg):return shot(i,s,e,intent,FOOD+fr,act+" No people, no hands eating; the grandmother narrates off-screen in her low elderly voice.",dlg,refs=(),light="Soft natural morning daylight from a window, gentle steam.")
def spec(obj,dur,board,vd,mode="on-camera"):
    refs=REFS if any(x['reference_ids'] for x in board) else []
    cons=["Ajji never wears spectacles, glasses, frames or lenses in any frame; her face is bare exactly as in the reference image.","In veranda shots only Ajji and ONE Partha appear; never a second Partha, twin or copy.","Nobody eats on camera and no food is ever in anyone's mouth; the plate of bondas only sits on the floor.","Inside-body shots are cute and educational: soft cartoon organs, no blood, no gore, no scary monsters.","No fire, flame, lamp or stove anywhere.","No ginger, lemon or green gram anywhere.","No deities, idols, stone carvings, statues or pictures of gods anywhere.","Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.","No captions, subtitles, titles, labels, signs, logos or lettering anywhere."]
    cons.append("Only the grandmother and Partha speak. Grandmother low, soft and elderly; Partha a natural five-year-old." if mode=="on-camera" else "Only the grandmother's voice is heard; no other voices.")
    return {"schema_version":1,"blueprint":{"id":"generic","selection_reason":"Animated grandmother explains to her grandson what happens to oily snacks inside the stomach, with cute inside-body cartoon scenes and Kannada narration; no named template fits."},
    "brief":{"objective":"Gentle health explainer: Gowri Ajji tells Partha what happens to an oily bonda inside the stomach, so children eat fried snacks only sometimes: "+obj,"audience":"Kannada-speaking families from Mandya and Mysuru on Instagram and YouTube.","placement":"Instagram Reels and YouTube Shorts, vertical, sound on.","subject":"Fictional cartoon characters Gowri Ajji and her grandson Partha at their village home near Malavalli, Mandya; explainer scenes show a cute cartoon bonda inside a cartoon stomach and intestine, and real home food.","verified_claims":["Fatty and fried meals stay longer in the stomach: fat slows stomach emptying.","Bile in the small intestine breaks fat into small droplets so it can be digested.","A lot of oily food can cause heaviness and indigestion in some people.","FSSAI advises against repeatedly reheated frying oil; ideally use oil once."],"call_to_action":"Like, share and subscribe, spoken by Partha."},
    "output":{"engine":"h3max","aspect_ratio":"9:16","duration_seconds":dur,"resolution":"768p"},
    "visual_direction":{"concept":"Partha wants one more bonda; Ajji shows him, through a cute cartoon journey inside the body, that oily food sits heavy in the stomach and takes long to digest, so fried snacks are for sometimes and home food is for every day.","setting":"The pillared front veranda of an old tiled-roof village house near Malavalli, Mandya, exactly as in the scene reference; explainer scenes inside a cute cartoon stomach and intestine; food scenes of real home food on a floor mat; no idols, pictures or writing.","look":"Soft rounded 3D animated storybook style matching the references; inside-body scenes in warm soft pink-orange glow, cute and clean; food scenes photorealistic; vertical 9:16, bottom fifth kept simple for titles.","continuity":"Veranda: exactly one Ajji and one Partha; Ajji maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes, no spectacles; Partha LIGHT BLUE half-sleeve shirt, navy shorts. A steel plate of golden bondas sits on the floor between them in the veranda shots; nobody eats."},
    "storyboard":board,"reference_images":refs,
    "audio":{"mode":mode,"language":"Kannada","accent":"Pure native Kannada of Mandya and Mysuru villages; no Hindi or North Indian accent at all","voice_direction":vd,"music":"Light, playful, warm original music: soft flute, pizzicato strings and gentle tabla, kept low under speech; no singing.","ambience":"Village birds on the veranda; soft gurgles and bubbles inside the stomach; no whoosh."},
    "constraints":cons,"assumptions":["Inside-body scenes are simplified cartoon illustrations for children, not medical imagery."]}
AJ="Only two voices. Ajji: natural, affectionate 70-year-old grandmother, warm mature female voice, low and soft, never squeaky. Partha: natural five-year-old boy, clear, not shrill. Ajji speaks slowly and calmly. Unhurried Mandya Kannada. "
VO="One voice only: a natural, affectionate 70-year-old Kannada grandmother telling a story, warm mature female voice, low and soft, never squeaky. She speaks slowly and calmly in unhurried Mandya Kannada."
S={}
P="Partha, the little boy, "
A="Ajji, the grandmother, "
S['op1']=spec("opening",8,[
 two("a",0,3000,"Hook.",P+"points at the plate of bondas on the floor and speaks eagerly in his small child voice; Ajji smiles, silent. Nobody eats.","ಅಜ್ಜಿ, ಇನ್ನೊಂದು ಬೋಂಡಾ ಕೊಡು!"),
 two("b",3000,6000,"Topic.",A+"gently pats her own tummy and speaks in her low calm elderly voice; Partha is silent.","ಹೊಟ್ಟೆ ಒಳಗೆ ಏನಾಗುತ್ತೆ ಗೊತ್ತಾ ಕಂದಾ?"),
 two("c",6000,8000,"Curious.",P+"leans in, wide-eyed, and speaks in his small child voice; Ajji is silent.","ಏನಾಗುತ್ತೆ ಅಜ್ಜಿ? ಹೇಳು!")],AJ+"Partha shot 1, Ajji shot 2, Partha shot 3.")
S['p1']=spec("into the stomach",15,[
 body("a",0,5000,"Journey.","the cute bonda character slides down a soft pink tube and lands with a soft plop in a warm pink stomach cave, where shiny digestive juice splashes gently around it","The bonda lands, blinks, and looks around surprised as juice bubbles around it."+BONDA,"ಬೋಂಡಾ ಹೊಟ್ಟೆಗೆ ಹೋದ ತಕ್ಷಣ, ಹೊಟ್ಟೆ ರಸ ಅದನ್ನ ಅರಗಿಸೋಕೆ ಶುರು ಮಾಡುತ್ತೆ."),
 body("b",5000,10000,"Problem.","inside the stomach, the same bonda sits stuck and heavy while small rice and vegetable characters float past it toward the exit","The bonda tries to move but stays stuck, oil dripping, looking tired."+BONDA,"ಆದ್ರೆ ಎಣ್ಣೆ ಜಾಸ್ತಿ ಇದ್ರೆ, ಊಟ ಹೊಟ್ಟೆಲೇ ತುಂಬಾ ಹೊತ್ತು ಉಳಿಯುತ್ತೆ."),
 two("c",10000,15000,"Realise.",P+"holds his tummy with both hands, surprised, and speaks in his small child voice; Ajji nods, silent.","ಅದಕ್ಕೇನಾ ಹೊಟ್ಟೆ ಭಾರ ಆಗೋದು ಅಜ್ಜಿ?")],AJ+"Ajji off-screen shots 1-2, Partha shot 3.")
S['p2']=spec("bile and old oil",15,[
 body("a",0,5000,"Science.","inside a soft cartoon small intestine tunnel, friendly little green-yellow bile droplets with happy faces break a big oil blob into many tiny shiny droplets","The bile droplets push and split the big oil blob into small droplets.","ಆಮೇಲೆ ಕರುಳಲ್ಲಿ ಪಿತ್ತರಸ ಬಂದು, ಎಣ್ಣೆಯನ್ನ ಸಣ್ಣ ಸಣ್ಣ ಹನಿ ಮಾಡುತ್ತೆ."),
 body("b",5000,10000,"Effort.","the same tunnel crowded with many big oil blobs; the little bile droplets wipe their brows, tired and sweating, working hard","The bile droplets work slowly through a pile of oil blobs, tired.","ಜಾಸ್ತಿ ಎಣ್ಣೆ ಬಂದ್ರೆ, ಅರಗಿಸೋಕೆ ತುಂಬಾ ಸಮಯ ಹಿಡಿಯುತ್ತೆ."),
 body("c",10000,15000,"Warning.","outside the body: a cute but tired dark-brown old oil drop character with droopy eyes sits in a steel bowl of dark, used frying oil on a kitchen shelf, no stove","The old oil drop coughs and frowns; a fresh golden oil drop beside it shakes its head.","ಮತ್ತೆ ಮತ್ತೆ ಕಾಯಿಸಿದ ಎಣ್ಣೆ ಅಂತೂ ಆರೋಗ್ಯಕ್ಕೆ ಒಳ್ಳೇದಲ್ಲ.")],VO,mode="voice-over")
S['p3']=spec("sometimes snack, everyday home food",15,[
 food("a",0,5000,"Balance.","a small steel plate with just two golden homemade bondas next to a clay bowl of fresh coconut chutney, slow push-in","Steam rises gently from the two bondas.","ಅದಕ್ಕೇ ಎಣ್ಣೆ ತಿಂಡಿ ಯಾವಾಗಲೋ ಒಂದ್ಸಲ, ಸ್ವಲ್ಪ ತಿನ್ನು."),
 food("b",5000,10000,"Everyday.","a home meal on a banana leaf: a dark brown ragi mudde ball, rice, green leafy palya, a clay bowl of curd and sliced banana and guava, slow push-in","Steam rises from the ragi mudde and rice.","ದಿನಾ ಮನೆ ಊಟ, ರಾಗಿ ಮುದ್ದೆ, ಸೊಪ್ಪು, ಹಣ್ಣು ತಿನ್ನು ಕಂದಾ."),
 two("c",10000,15000,"Promise.",P+"raises one finger with a cheeky smile and speaks in his small child voice; Ajji laughs softly, silent.","ಸರಿ ಅಜ್ಜಿ! ಇವತ್ತಿಂದ ಒಂದೇ ಬೋಂಡಾ!")],AJ+"Ajji off-screen shots 1-2, Partha shot 3.")
S['end1']=spec("ending",14,[
 two("a",0,4500,"Lesson.",A+"strokes Partha's hair and speaks warmly in her low elderly voice; Partha listens.","ರುಚಿ ಜೊತೆ ಆರೋಗ್ಯನೂ ಮುಖ್ಯ ಕಂದಾ."),
 two("b",4500,9000,"Ask.","Ajji looks at the camera with a warm smile and speaks in her low elderly voice; Partha is silent.","ಮಕ್ಕಳೇ, ನೀವು ವಾರಕ್ಕೆ ಎಷ್ಟು ಸಲ ಎಣ್ಣೆ ತಿಂಡಿ ತಿಂತೀರಾ?"),
 two("c",9000,11500,"Follow.",P+"points at the camera and speaks in his small calm child voice; Ajji is silent.","ಇಷ್ಟ ಆದ್ರೆ ನಮ್ಮ ಪೇಜ್ ಫಾಲೋ ಮಾಡಿ!"),
 two("d",11500,14000,"Call to action.",P+"waves happily and speaks in his small calm child voice; Ajji waves too, silent.","ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!")],AJ+"Ajji shots 1-2, Partha shots 3-4.")
for k,v in S.items():
    assert len(v['audio']['voice_direction'])<=300,k
    for x in v['storyboard']:
        assert len(x['framing'])<=350,(k,x['id'],len(x['framing']))
        assert len(x['action'])<=600,(k,x['id'])
        w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(k,x['id'],w)
    json.dump(v,open(f'spec_en_{k}.json','w'))
print(list(S))
