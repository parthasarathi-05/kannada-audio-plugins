import json
TWO="Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, sitting together on the pillared front veranda of their village house (same place as the scene reference), only these two people; shallow depth of field."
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
    cons=["Ajji never wears spectacles, glasses, frames or lenses in any frame; her face is bare exactly as in the reference image.","In veranda shots only Ajji and ONE Partha appear; never a second Partha, twin or copy.","Nobody eats on camera.","Sir M. Visvesvaraya is shown only from behind, in silhouette or at a distance: a tall elderly engineer in a Mysore peta turban and long coat; never a clear face.","No fire, flame, lamp or stove anywhere.","No ginger, lemon or green gram anywhere.","No deities, idols, stone carvings, statues or pictures of gods anywhere.","Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.","No captions, subtitles, titles, labels, signs, logos or lettering anywhere."]
    cons.append("Only the grandmother and Partha speak. Grandmother low, soft and elderly; Partha a natural five-year-old." if mode=="on-camera" else "Only the grandmother's voice is heard; no other voices.")
    return {"schema_version":1,"blueprint":{"id":"generic","selection_reason":"Animated grandmother tells her grandson the true story of Sir M. Visvesvaraya's automatic dam gates, with historical and explainer scenes and Kannada narration; no named template fits."},
    "brief":{"objective":"True history explainer: Gowri Ajji tells Partha how Sir M. Visvesvaraya invented automatic dam gates that open and close by themselves, later used at KRS dam near Mandya: "+obj,"audience":"Kannada-speaking families from Mandya and Mysuru on Instagram and YouTube.","placement":"Instagram Reels and YouTube Shorts, vertical, sound on.","subject":"Fictional cartoon characters Gowri Ajji and her grandson Partha at their village home near Malavalli, Mandya; story scenes show an old stone dam with automatic gates, a period engineer seen only from behind or at a distance, and Mandya fields.","verified_claims":["Sir M. Visvesvaraya was born on 15 September 1861 in Muddenahalli, Chikkaballapur; his birthday is observed as Engineers' Day in India.","In 1903 his patented automatic floodgates were first installed at Khadakwasla reservoir near Pune.","The gates use a float in a well, a dead weight, chains and pulleys: when the reservoir is full the float rises, the weight falls and the gates lift; they close as the water falls.","The same automatic gate system was used at Krishna Raja Sagara (KRS) dam near Mandya, whose water irrigates Mandya's fields."],"call_to_action":"Like, share and subscribe, spoken by Partha."},
    "output":{"engine":"h3max","aspect_ratio":"9:16","duration_seconds":dur,"resolution":"768p"},
    "visual_direction":{"concept":"Partha heard that the KRS gates open by themselves; Ajji tells him about Sir M. Visvesvaraya, a boy from Muddenahalli who became a great engineer, how his float-and-weight gates work with no electricity, and how that water turns Mandya's fields green.","setting":"The pillared front veranda of an old tiled-roof village house near Malavalli, Mandya, exactly as in the scene reference; story scenes: an 1860s Karnataka village, an old engineering office with blueprints, a big old granite stone dam on a river with a row of iron gates, a stone float well with chains and pulleys, green paddy and sugarcane fields with a canal; no idols, pictures or writing.","look":"Soft rounded 3D animated storybook style matching the references; story scenes in warm golden, slightly sepia historical light; gate mechanism scenes clean and clear like a cute 3D model; vertical 9:16, bottom fifth kept simple for titles.","continuity":"Veranda: exactly one Ajji and one Partha; Ajji maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes, no spectacles; Partha LIGHT BLUE half-sleeve shirt, navy shorts."},
    "storyboard":board,"reference_images":refs,
    "audio":{"mode":mode,"language":"Kannada","accent":"Pure native Kannada of Mandya and Mysuru villages; no Hindi or North Indian accent at all","voice_direction":vd,"music":"Proud, warm original music: flute, veena and soft strings building gently, kept low under speech; no singing.","ambience":"Village birds on the veranda; rushing water, creaking chains and clanking iron in dam scenes; no whoosh."},
    "constraints":cons,"assumptions":["Historical scenes are artistic reconstructions; the engineer is never shown face-on."]}
AJ="Only two voices. Ajji: natural, affectionate 70-year-old grandmother, warm mature female voice, low and soft, never squeaky. Partha: natural five-year-old boy, clear, not shrill. Ajji speaks slowly and calmly. Unhurried Mandya Kannada. "
VO="One voice only: a natural, affectionate 70-year-old Kannada grandmother telling a story, warm mature female voice, low and soft, never squeaky. She speaks slowly and calmly in unhurried Mandya Kannada."
HIST="Vertical cinematic shot in soft rounded 3D animation, historical: "
def hist(i,s,e,intent,fr,act,dlg,light="Warm golden, slightly sepia historical daylight, soft haze."):return shot(i,s,e,intent,HIST+fr,act+" Nobody on screen speaks; the grandmother narrates off-screen in her low elderly voice.",dlg,refs=(),light=light)
DAM="a huge old granite stone dam across a wide river in Karnataka, a long row of rectangular iron sluice gates along its top"
MECH="a clear cute 3D cutaway model of the gate system: the reservoir, a round stone well beside it with a big floating drum inside, a heavy stone counterweight hanging on a chain over pulleys, and an iron gate on the dam crest"
CL="Clean bright soft daylight, clear and easy to read."
BR="Bright natural morning daylight, spray and mist."
S={}
P="Partha, the little boy, "
A="Ajji, the grandmother, "
S['op1']=spec("opening",10,[
 hist("a",0,3500,"Hook: gates open by themselves.",DAM+"; the iron gates slowly lift by themselves and white water gushes out, nobody on the dam","The gates rise on their chains all together as foaming water roars out.","ಅಜ್ಜಿ, KRS ಗೇಟ್ ಯಾರೂ ತೆಗೆಯದೇ ತಾನೇ ತೆಗೀತಂತೆ!",light=BR),
 two("b",3500,7000,"Answer.",A+"smiles proudly and speaks in her low calm elderly voice; Partha listens, amazed.","ಹೌದು ಕಂದಾ! ಅದು ವಿಶ್ವೇಶ್ವರಯ್ಯನವರ ಜಾಣತನ!"),
 two("c",7000,10000,"Curious.",P+"leans in, wide-eyed, and speaks in his small child voice; Ajji is silent.","ಯಾರು ಅಜ್ಜಿ ಅವರು? ಹೇಳು!")],AJ+"Partha off-screen shot 1, Ajji shot 2, Partha shot 3.")
S['p1']=spec("the boy who became an engineer",15,[
 hist("a",0,5000,"Humble start.","an 1860s Karnataka village with tiled mud houses; a thin village boy in a white dhoti and shirt reads a book under a big banyan tree, seen from the side","The boy turns a page, concentrating.","ಅವರು ಚಿಕ್ಕಬಳ್ಳಾಪುರದ ಮುದ್ದೇನಹಳ್ಳಿಯ ಸಾಮಾನ್ಯ ಕುಟುಂಬದಲ್ಲಿ ಹುಟ್ಟಿದ್ರು."),
 hist("b",5000,10000,"Rise.","an old engineering office with wooden desks; a tall engineer in a Mysore peta turban and long dark coat, seen from behind, studies a large blueprint of a dam with drawing instruments","He traces a line on the blueprint with a pencil.","ಕಷ್ಟಪಟ್ಟು ಓದಿ, ದೊಡ್ಡ ಎಂಜಿನಿಯರ್ ಆದ್ರು."),
 hist("c",10000,15000,"First invention.","an old stone reservoir dam near Pune in 1903, workers at a distance fixing a row of new iron gates on its crest; the engineer in turban stands far away watching","The workers lower a new iron gate into place as the engineer watches from afar.","ಸಾವಿರದ ಒಂಬೈನೂರ ಮೂರರಲ್ಲಿ, ಪುಣೆಯ ಖಡಕ್‌ವಾಸ್ಲಾದಲ್ಲಿ ಮೊದಲ ಸ್ವಯಂಚಾಲಿತ ಗೇಟ್ ಹಾಕಿದ್ರು.")],VO,mode="voice-over")
S['p2']=spec("how the gates work",15,[
 hist("a",0,5000,"Float rises.",MECH+"; water flows from the full reservoir into the well","The well fills and the floating drum rises up.","ನೀರು ಪೂರ್ತಿ ತುಂಬಿದಾಗ, ಪಕ್ಕದ ಬಾವಿಯಲ್ಲಿ ತೇಲುವ ಡಬ್ಬ ಮೇಲೆ ಬರುತ್ತೆ.",light=CL),
 hist("b",5000,10000,"Gate lifts.",MECH+"; close on the pulleys and chain","The stone counterweight drops down and the chain pulls the iron gate up; water rushes out under it.","ಭಾರದ ಕಲ್ಲು ಕೆಳಗೆ ಇಳಿದು, ಸರಪಳಿ ಗೇಟನ್ನ ಎಳೆದು ತೆಗೆಯುತ್ತೆ.",light=CL),
 hist("c",10000,15000,"Gate closes.",MECH+"; the reservoir level drops","The well drains, the drum sinks and the iron gate slides back down and closes by itself.","ನೀರು ಕಡಿಮೆ ಆದ್ರೆ, ಗೇಟ್ ತಾನೇ ಮುಚ್ಚಿಕೊಳ್ಳುತ್ತೆ. ಕರೆಂಟ್ ಬೇಡ, ಮನುಷ್ಯ ಬೇಡ!",light=CL)],VO,mode="voice-over")
S['p3']=spec("KRS and Mandya",15,[
 hist("a",0,5000,"Home connection.",DAM+", the Kaveri river, wide blue reservoir behind, aerial view moving along the gates","Water spills gently through a few open gates.","ಇದೇ ಗೇಟ್‌ಗಳನ್ನ ನಮ್ಮ ಮಂಡ್ಯದ KRS ಅಣೆಕಟ್ಟೆಗೂ ಹಾಕಿದ್ರು.",light=BR),
 hist("b",5000,10000,"Impact.","a long irrigation canal of clear water running between bright green paddy fields and tall sugarcane fields in Mandya, coconut palms, no people","Water flows along the canal into the paddy fields.","ಆ ನೀರಿಂದಲೇ ನಮ್ಮ ಭತ್ತ, ಕಬ್ಬಿನ ಗದ್ದೆ ಹಸಿರಾಗಿದೆ.",light=BR),
 two("c",10000,15000,"Dream.",P+"sits up proudly with a big smile and speaks in his small child voice; Ajji smiles, silent.","ವಾವ್! ನಾನೂ ದೊಡ್ಡ ಎಂಜಿನಿಯರ್ ಆಗ್ತೀನಿ ಅಜ್ಜಿ!")],AJ+"Ajji off-screen shots 1-2, Partha shot 3.")
S['end1']=spec("ending",14,[
 two("a",0,4500,"Lesson.",A+"strokes Partha's hair and speaks warmly in her low elderly voice; Partha listens.","ಅವರ ಹುಟ್ಟುಹಬ್ಬ ಸೆಪ್ಟೆಂಬರ್ ಹದಿನೈದು, ಅದೇ ಎಂಜಿನಿಯರ್ಸ್ ಡೇ ಕಂದಾ."),
 two("b",4500,9000,"Ask.","Ajji looks at the camera with a warm smile and speaks in her low elderly voice; Partha is silent.","ಮಕ್ಕಳೇ, ನಿಮ್ಮ ಊರಿನ ಹತ್ತಿರ ಯಾವ ಡ್ಯಾಮ್ ಇದೆ? ಕಾಮೆಂಟ್ ಮಾಡಿ!"),
 two("c",9000,11500,"Follow.",P+"points at the camera and speaks in his small calm child voice; Ajji is silent.","ಇಷ್ಟ ಆದ್ರೆ ನಮ್ಮ ಪೇಜ್ ಫಾಲೋ ಮಾಡಿ!"),
 two("d",11500,14000,"Call to action.",P+"waves happily and speaks in his small calm child voice; Ajji waves too, silent.","ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!")],AJ+"Ajji shots 1-2, Partha shots 3-4.")
for k,v in S.items():
    assert len(v['audio']['voice_direction'])<=300,k
    for x in v['storyboard']:
        assert len(x['framing'])<=350,(k,x['id'],len(x['framing']))
        assert len(x['action'])<=600,(k,x['id'])
        w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(k,x['id'],w)
    json.dump(v,open(f'spec_mv_{k}.json','w'))
print(list(S))
