import json
TWO="Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, standing together in the storage room of their village house on a Sunday late morning: blue wooden door, shelf of clay pots, sunlit window; clean bare floor, NO stove, fire, firewood or logs; only these two people; shallow depth of field."
FACE=" Ajji's face is exactly like the reference image, with nothing at all on her face."
IN="Soft late-morning sunlight from the window, warm and natural."
FOOD="Natural daylight, real steam, true colours."
HANDS=" Only Ajji's real elderly hands with green glass and gold bangles and a maroon saree edge are seen; no faces, no boy."
def sh(i,s,e,intent,fr,act,dlg,refs,light,cam="Slow push-in."):
    return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement=cam,lighting=light,reference_ids=refs,dialogue=dlg,transition="cut")
def two(i,s,e,intent,act,dlg):return sh(i,s,e,intent,TWO,act+FACE,dlg,["duo","partha"],IN)
def food(i,s,e,intent,fr,act,dlg):return sh(i,s,e,intent,"Vertical photorealistic macro close-up of real food: "+fr,act+HANDS+" The grandmother narrates off-screen in her low elderly voice.",dlg,[],FOOD,"Slow macro push-in.")
def spec(obj,dur,board,vd,AMB="Quiet village day: birds and a soft breeze; no fire sounds."):
    return {"schema_version":1,"blueprint":{"id":"generic","selection_reason":"Animated grandmother-grandson cooking reel with on-camera Kannada dialogue and natural food close-ups; no named template fits."},
    "brief":{"objective":"Sunday village meal: Gowri Ajji makes a Mandya village banana-leaf meal (ragi mudde, bassaru, palya, rice, curd): "+obj,"audience":"Kannada-speaking families from Mandya and Mysuru on Instagram and YouTube.","placement":"Instagram Reels and YouTube Shorts, vertical, sound on.","subject":"Fictional cartoon characters Gowri Ajji and her grandson Partha at their village home near Malavalli, Mandya; cooking close-ups show real, natural food cooked on a firewood stove in clay pots.","verified_claims":["Ragi mudde is made by stirring finger-millet flour into boiling water and shaping balls; bassaru uses the water of cooked dal and greens with a ground masala, and the drained dal and greens become palya."],"call_to_action":"Like, share and subscribe, spoken by Partha."},
    "output":{"engine":"h3max","aspect_ratio":"9:16","duration_seconds":dur,"resolution":"768p"},
    "visual_direction":{"concept":"A relaxed Sunday: Ajji cooks a traditional Mandya village meal on a firewood stove and serves it on a banana leaf.","setting":"Old village house near Malavalli, Mandya on a Sunday: storage room with blue wooden door, clay pots shelf and sunlit window for the two-shots; a mud firewood stove with a clay pan only in the food close-ups; no idols, pictures or writing.","look":"Characters in soft rounded 3D animated storybook style matching the references; food close-ups photorealistic, natural texture and steam, steel and clay vessels; vertical 9:16, bottom fifth kept simple for titles.","continuity":"Exactly one Ajji and exactly one Partha in every people shot, never duplicated. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes, no spectacles. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."},
    "storyboard":board,
    "reference_images":[
     {"id":"duo","role":"presenter","subject_kind":"fictional","description":"Cartoon reference of Gowri Ajji and little Partha.","preserve_details":["Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face, no spectacles, exactly as in this image","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"],"source":{"kind":"canva_asset","asset_id":"MAHcOmtCGwg"}},
     {"id":"partha","role":"detail","subject_kind":"fictional","description":"Face reference for little Partha, about five years old.","preserve_details":["Short black hair, round cheerful face, big dark eyes","LIGHT BLUE half-sleeve shirt and navy shorts, never yellow"],"source":{"kind":"canva_asset","asset_id":"MAHcOv8ohoY"}}],
    "audio":{"mode":"on-camera","language":"Kannada","accent":"Pure native Kannada of Mandya and Mysuru villages; no Hindi or North Indian accent at all","voice_direction":vd,"music":"Light original South Indian instrumental, soft flute and veena with a warm, homely rhythm, always under the voices; no singing.","ambience":AMB},
    "constraints":["Ajji never wears spectacles, glasses, frames or lenses in any frame; her face is bare exactly as in the reference image.","Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji.","No stove, fire or flame in any shot with Partha; the stove appears only in the food close-ups with Ajji's hands.","No lemon, no ginger, no green gram anywhere, not even in background bowls.","Nobody eats on camera; food is only cooked and served.","Only the grandmother and the boy speak. Grandmother low, soft and elderly; boy a natural five-year-old.","Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.","No captions, subtitles, titles, signs, logos or lettering anywhere."],
    "assumptions":["Traditional Mandya village meal made the usual home way; visuals are original."]}
AJ="Only two voices. Ajji: natural, affectionate 70-year-old grandmother, warm mature female voice, low and soft, never squeaky. Partha: natural five-year-old boy, clear, not shrill. Ajji speaks slowly and calmly. Unhurried Mandya Kannada. "
S={}
S['op1']=spec("opening",8,[
 two("a",0,3000,"Hook.","Partha, the little boy, peeks up at Ajji curiously and speaks in his small child voice; Ajji smiles, silent.","ಅಜ್ಜಿ, ಏನ್ ಅಡುಗೆ ಮಾಡ್ತಾ ಇದ್ದೀಯಾ?"),
 two("b",3000,6000,"Answer.","Ajji, the grandmother, smiles proudly and speaks in her low elderly voice; Partha is silent.","ಭಾನುವಾರ ಕಂದಾ, ಹಳ್ಳಿ ಬಾಳೆಎಲೆ ಊಟ!"),
 two("c",6000,8000,"Excited.","Partha, the little boy, claps his hands happily and speaks in his small child voice; Ajji is silent.","ವಾವ್! ಏನೇನು ಅಜ್ಜಿ?")],AJ+"Partha shot 1, Ajji shot 2, Partha shot 3.")
S['p1']=spec("ragi mudde",15,[
 food("a",0,5000,"Mudde starts.","a black clay pot of boiling water on a mud firewood stove with glowing wood, reddish-brown ragi flour being poured in","The hands pour ragi flour from a steel bowl into the boiling water.","ಮೊದಲು ರಾಗಿ ಮುದ್ದೆ. ಕುದಿಯೋ ನೀರಿಗೆ ರಾಗಿ ಹಿಟ್ಟು ಹಾಕಿ."),
 food("b",5000,10000,"Stir and shape.","the clay pot: a thick wooden mudde stick stirring dark ragi dough, then smooth round ragi balls on a wet wooden plate","The hands stir firmly with the wooden stick, then shape smooth balls with wet palms.","ಮುದ್ದೆ ಕೋಲಲ್ಲಿ ಚೆನ್ನಾಗಿ ತಿರುವಿ, ಉಂಡೆ ಮಾಡಿ."),
 two("c",10000,15000,"Curious.","Partha, the little boy, tilts his head and speaks in his small child voice; Ajji smiles, silent.","ಮುದ್ದೆ ಜೊತೆ ಏನು ಅಜ್ಜಿ?")],AJ+"Ajji off-screen shots 1-2, Partha shot 3.",AMB="Firewood crackle, bubbling pot, then a quiet room.")
S['p2']=spec("bassaru and palya",15,[
 food("a",0,5000,"Cook.","a clay pot with cooked toor dal and fresh green leafy greens, the thin cooking water being strained into a steel bowl","The hands strain the water from the cooked dal and greens into a bowl.","ಬೇಳೆ, ಸೊಪ್ಪು ಬೇಯಿಸಿ, ಮೇಲಿನ ನೀರು ಬೇರೆ ಇಡಿ."),
 food("b",5000,10000,"Grind.","a traditional stone grinding slab: grated coconut, dry red chillies, garlic cloves, cumin and onion being ground into a red paste","The hands grind the masala with the stone roller.","ತೆಂಗಿನಕಾಯಿ, ಮೆಣಸು, ಬೆಳ್ಳುಳ್ಳಿ ಕಲ್ಲಲ್ಲಿ ರುಬ್ಬಿ."),
 food("c",10000,15000,"Bassaru.","a clay pot of red, bubbling bassaru with steam, and beside it a clay bowl of dal and greens palya with mustard seasoning","The hands stir the masala into the strained water with a wooden ladle.","ಆ ನೀರಿಗೆ ಮಸಾಲೆ ಸೇರಿಸಿದ್ರೆ ಬಸ್ಸಾರು! ಬೇಳೆ ಸೊಪ್ಪು ಪಲ್ಯ.")],AJ+"Ajji off-screen narration in all three shots.",AMB="Firewood crackle, stone grinding, soft bubbling.")
S['p3']=spec("banana-leaf serving",15,[
 food("a",0,6000,"Serve.","a fresh green banana leaf on a red-oxide floor: a round ragi mudde, white rice, red bassaru in a small bowl, green palya, thick curd and a papad","The hands place each item on the banana leaf one by one.","ಬಾಳೆ ಎಲೆ ಮೇಲೆ ಮುದ್ದೆ, ಅನ್ನ, ಬಸ್ಸಾರು, ಪಲ್ಯ, ಮೊಸರು."),
 two("b",6000,10000,"Wow.","Partha, the little boy, opens his eyes wide and speaks in his small child voice; Ajji smiles, silent.","ಅಬ್ಬಾ! ಹಬ್ಬದೂಟ ತರಾ ಇದೆ ಅಜ್ಜಿ!"),
 two("c",10000,15000,"Warm.","Ajji, the grandmother, puts her arm around Partha and speaks in her low elderly voice; Partha smiles.","ಎಲ್ಲಾ ಒಟ್ಟಿಗೆ ಕೂತು ಊಟ ಮಾಡೋದೇ ಖುಷಿ ಕಂದಾ!")],AJ+"Ajji off-screen shot 1, Partha shot 2, Ajji shot 3.")
S['end1']=spec("ending",14,[
 two("a",0,4500,"Lesson.","Ajji, the grandmother, pats Partha's head and speaks warmly in her low elderly voice; Partha listens.","ಮನೆ ಊಟದ ರುಚಿನೇ ಬೇರೆ ಕಂದಾ."),
 two("b",4500,9000,"Ask.","Ajji looks at the camera with a warm smile and speaks in her low elderly voice; Partha is silent.","ಮಕ್ಕಳೇ, ನಿಮ್ಮ ಮನೆ ಭಾನುವಾರದ ಊಟ ಏನು?"),
 two("c",9000,11500,"Follow.","Partha, the little boy, points at the camera and speaks in his small child voice; Ajji is silent.","ಇಷ್ಟ ಆದ್ರೆ ನಮ್ಮ ಪೇಜ್ ಫಾಲೋ ಮಾಡಿ!"),
 two("d",11500,14000,"Call to action.","Partha, the little boy, waves happily and speaks in his small child voice; Ajji waves too, silent.","ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!")],AJ+"Ajji shots 1-2, Partha shots 3-4.")
for k,v in S.items():
    assert len(v['audio']['voice_direction'])<=300,k
    for x in v['storyboard']:
        assert len(x['framing'])<=350,(k,x['id'],len(x['framing']))
        w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(k,x['id'],w)
    if not any(x['reference_ids'] for x in v['storyboard']): v['reference_images']=[]
    json.dump(v,open(f'spec_vm_{k}.json','w'))
print(list(S))
