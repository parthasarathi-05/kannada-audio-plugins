import json
TWO="Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, standing together in the storage room of their village house in the early morning: blue wooden door, shelf of clay pots, sunlit window; clean bare floor, NO stove, fire, firewood or logs; only these two people; shallow depth of field."
FACE=" Ajji's face is exactly like the reference image, with nothing at all on her face."
IN="Soft early-morning sunlight from the window, warm and natural."
FOOD="Natural morning daylight, real steam, true colours."
HANDS=" Only Ajji's real elderly hands with green glass and gold bangles and a maroon saree edge are seen; no faces, no boy."
def sh(i,s,e,intent,fr,act,dlg,refs,light,cam="Slow push-in."):
    return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement=cam,lighting=light,reference_ids=refs,dialogue=dlg,transition="cut")
def two(i,s,e,intent,act,dlg):return sh(i,s,e,intent,TWO,act+FACE,dlg,["duo","partha"],IN)
def food(i,s,e,intent,fr,act,dlg):return sh(i,s,e,intent,"Vertical photorealistic macro close-up of real food: "+fr,act+HANDS+" The grandmother narrates off-screen in her low elderly voice.",dlg,[],FOOD,"Slow macro push-in.")
def spec(obj,dur,board,vd,AMB="Quiet village morning: birds and a distant rooster; no fire sounds."):
    return {"schema_version":1,"blueprint":{"id":"generic","selection_reason":"Animated grandmother-grandson cooking reel with on-camera Kannada dialogue and natural food close-ups; no named template fits."},
    "brief":{"objective":"Saturday-morning 10-minute breakfast: Gowri Ajji makes Mandya-style avalakki oggarane (seasoned flattened rice) for Partha before school: "+obj,"audience":"Kannada-speaking families from Mandya and Mysuru on Instagram and YouTube.","placement":"Instagram Reels and YouTube Shorts, vertical, sound on.","subject":"Fictional cartoon characters Gowri Ajji and her grandson Partha at their village home near Malavalli, Mandya; cooking close-ups show real, natural food cooked on a firewood stove in clay pots.","verified_claims":["Common home recipe for avalakki oggarane, made without lemon or ginger per the channel's rule."],"call_to_action":"Like, share and subscribe, spoken by Partha."},
    "output":{"engine":"h3max","aspect_ratio":"9:16","duration_seconds":dur,"resolution":"768p"},
    "visual_direction":{"concept":"A busy Saturday morning: Partha is in a hurry for school and Ajji makes a quick, tasty avalakki oggarane in ten minutes, old village style.","setting":"Old village house near Malavalli, Mandya on a Saturday morning: storage room with blue wooden door, clay pots shelf and sunlit window for the two-shots; a mud firewood stove with a clay pan only in the food close-ups; no idols, pictures or writing.","look":"Characters in soft rounded 3D animated storybook style matching the references; food close-ups photorealistic, natural texture and steam, steel and clay vessels; vertical 9:16, bottom fifth kept simple for titles.","continuity":"Exactly one Ajji and exactly one Partha in every people shot, never duplicated. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes, no spectacles. Partha: LIGHT BLUE half-sleeve shirt, navy shorts, a small red school bag on his back."},
    "storyboard":board,
    "reference_images":[
     {"id":"duo","role":"presenter","subject_kind":"fictional","description":"Cartoon reference of Gowri Ajji and little Partha.","preserve_details":["Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face, no spectacles, exactly as in this image","Partha: light blue half-sleeve shirt, navy shorts","Soft rounded 3D animated storybook style"],"source":{"kind":"canva_asset","asset_id":"MAHcOmtCGwg"}},
     {"id":"partha","role":"detail","subject_kind":"fictional","description":"Face reference for little Partha, about five years old.","preserve_details":["Short black hair, round cheerful face, big dark eyes","LIGHT BLUE half-sleeve shirt and navy shorts, never yellow"],"source":{"kind":"canva_asset","asset_id":"MAHcOv8ohoY"}}],
    "audio":{"mode":"on-camera","language":"Kannada","accent":"Pure native Kannada of Mandya and Mysuru villages; no Hindi or North Indian accent at all","voice_direction":vd,"music":"Light original South Indian instrumental, soft morning flute with a gentle, lightly brisk rhythm, always under the voices; no singing.","ambience":AMB},
    "constraints":["Ajji never wears spectacles, glasses, frames or lenses in any frame; her face is bare exactly as in the reference image.","Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji.","No stove, fire or flame in any shot with Partha; the stove appears only in the food close-ups with Ajji's hands.","No lemon, no ginger, no green gram anywhere, not even in background bowls.","Nobody eats on camera; food is only cooked, served and packed.","Only the grandmother and the boy speak. Grandmother low, soft and elderly; boy a natural five-year-old.","Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.","No captions, subtitles, titles, signs, logos or lettering anywhere."],
    "assumptions":["Avalakki oggarane made the usual Karnataka home way; visuals are original."]}
AJ="Only two voices. Ajji: natural, affectionate 70-year-old grandmother, warm mature female voice, low and soft, never squeaky. Partha: natural five-year-old boy, clear, not shrill. Ajji speaks slowly and calmly. Unhurried Mandya Kannada. "
S={}
S['op1']=spec("opening",8,[
 two("a",0,3000,"Hook.","Partha, the little boy, tugs Ajji's saree edge in a hurry and speaks in his small child voice; Ajji smiles, silent.","ಅಜ್ಜಿ, ಬೇಗ! ಸ್ಕೂಲ್‌ಗೆ ಲೇಟ್ ಆಗುತ್ತೆ!"),
 two("b",3000,6000,"Answer.","Ajji, the grandmother, shows ten fingers with a calm smile and speaks in her low elderly voice; Partha is silent.","ಹತ್ತೇ ನಿಮಿಷ ಕಂದಾ, ಅವಲಕ್ಕಿ ಒಗ್ಗರಣೆ!"),
 two("c",6000,8000,"Ready.","Partha, the little boy, nods quickly and speaks in his small child voice; Ajji is silent.","ಸರಿ ಅಜ್ಜಿ, ಬೇಗ ಮಾಡು!")],AJ+"Partha shot 1, Ajji shot 2, Partha shot 3.")
S['p1']=spec("washing and soaking",15,[
 food("a",0,4000,"Rinse.","thick white flattened rice (avalakki) in a steel sieve over a steel bowl, water poured from a brass pot","The hands rinse the avalakki once and leave it to soak.","ಗಟ್ಟಿ ಅವಲಕ್ಕಿನ ಒಂದ್ಸಲ ತೊಳೆದು, ಐದು ನಿಮಿಷ ನೆನೆಸಿ."),
 food("b",4000,9000,"Prep.","on a wooden board: sliced onion, slit green chillies, fresh curry leaves, raw peanuts, fresh grated coconut and coriander leaves in small steel bowls","The hands arrange the small bowls one by one.","ಈರುಳ್ಳಿ, ಹಸಿಮೆಣಸು, ಕರಿಬೇವು, ಕಡ್ಲೆಬೀಜ, ತೆಂಗಿನಕಾಯಿ ತುರಿ ರೆಡಿ ಮಾಡ್ಕೊಳ್ಳಿ."),
 food("c",9000,12500,"Check.","soaked soft avalakki in the steel sieve","Two fingers gently press a few flakes to show they are soft.","ಒತ್ತಿದ್ರೆ ಮೆತ್ತಗಿರಬೇಕು."),
 two("d",12500,15000,"Reaction.","Partha, the little boy, raises his eyebrows happily and speaks in his small child voice; Ajji nods, silent.","ಅಷ್ಟೇನಾ? ತುಂಬಾ ಸುಲಭ!")],AJ+"Ajji off-screen narration shots 1 to 3, Partha on camera shot 4.")
S['p2']=spec("the seasoning",15,[
 food("a",0,5000,"Tempering.","a black clay pan on a mud firewood stove with glowing wood; hot oil with mustard seeds crackling and peanuts turning golden","The hands add mustard seeds and peanuts with a small steel spoon.","ಎಣ್ಣೆ ಕಾದ ಮೇಲೆ ಸಾಸಿವೆ, ಕಡ್ಲೆಬೀಜ ಹುರೀರಿ."),
 food("b",5000,10000,"Onion.","the clay pan: sliced onion, green chillies and curry leaves sizzling, a pinch of turmeric turning it golden","The hands add onion, chillies, curry leaves and turmeric and stir with a wooden ladle.","ಈರುಳ್ಳಿ, ಹಸಿಮೆಣಸು, ಕರಿಬೇವು, ಚಿಟಿಕೆ ಅರಿಶಿನ ಹಾಕಿ ಬಾಡಿಸಿ."),
 food("c",10000,15000,"Mix.","the clay pan: soaked avalakki turning yellow as it is mixed with the seasoning, soft steam rising","The hands add the avalakki, salt and a pinch of sugar and mix gently with the wooden ladle.","ಅವಲಕ್ಕಿ, ಉಪ್ಪು, ಚಿಟಿಕೆ ಸಕ್ಕರೆ ಹಾಕಿ ನಿಧಾನಕ್ಕೆ ಕಲಸಿ.")],AJ+"Ajji off-screen narration in all three shots.",AMB="Firewood crackle, mustard seeds popping, soft sizzle.")
S['p3']=spec("ready and packed",15,[
 food("a",0,5000,"Finish.","steaming yellow avalakki oggarane with peanuts and curry leaves in a steel plate, fresh grated coconut and coriander sprinkled on top, an open steel tiffin box beside it","The hands sprinkle coconut and coriander, then spoon some into the tiffin box.","ಕೊನೇಲಿ ತೆಂಗಿನಕಾಯಿ ತುರಿ, ಕೊತ್ತಂಬರಿ ಹಾಕಿದ್ರೆ ರೆಡಿ!"),
 two("b",5000,9000,"Surprise.","Partha, the little boy, opens his eyes wide in happy surprise and speaks in his small child voice; Ajji smiles, silent.","ಇಷ್ಟು ಬೇಗ ರೆಡಿನಾ ಅಜ್ಜಿ?!"),
 two("c",9000,15000,"Tiffin.","Ajji hands Partha a closed round steel tiffin box and speaks in her low elderly voice; Partha hugs the box happily.","ಹೂಂ ಕಂದಾ, ಡಬ್ಬಿಗೂ ಹಾಕಿದ್ದೀನಿ!")],AJ+"Ajji off-screen shot 1, Partha shot 2, Ajji shot 3.")
S['end1']=spec("ending",14,[
 two("a",0,4500,"Lesson.","Ajji, the grandmother, pats Partha's head and speaks warmly in her low elderly voice; Partha listens.","ಅವಸರ ಇದ್ರೂ ಹೊಟ್ಟೆ ಖಾಲಿ ಬಿಡಬಾರದು ಕಂದಾ."),
 two("b",4500,9000,"Ask.","Ajji looks at the camera with a warm smile and speaks in her low elderly voice; Partha is silent.","ಮಕ್ಕಳೇ, ಈ ಹತ್ತು ನಿಮಿಷದ ತಿಂಡಿ ಇಷ್ಟ ಆಯ್ತಾ?"),
 two("c",9000,11500,"Follow.","Partha, the little boy, points at the camera and speaks in his small child voice; Ajji is silent.","ಇಷ್ಟ ಆದ್ರೆ ನಮ್ಮ ಪೇಜ್ ಫಾಲೋ ಮಾಡಿ!"),
 two("d",11500,14000,"Call to action.","Partha, the little boy, waves happily and speaks in his small child voice; Ajji waves too, silent.","ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!")],AJ+"Ajji shots 1-2, Partha shots 3-4.")
for k,v in S.items():
    assert len(v['audio']['voice_direction'])<=300,k
    for x in v['storyboard']:
        assert len(x['framing'])<=350,(k,x['id'],len(x['framing']))
        w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(k,x['id'],w)
    if not any(x['reference_ids'] for x in v['storyboard']): v['reference_images']=[]
    json.dump(v,open(f'spec_av_{k}.json','w'))
print(list(S))
