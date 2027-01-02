# Sunday special donne biryani (key bi): writes spec_bi_{op1,p1,p2,p3,end1}.json from the avalakki template.
import json, copy
base = json.load(open('spec_av_p1.json'))
TWO = ("Vertical medium two-shot: Ajji (bare eyes) on the LEFT and the single boy Partha on the RIGHT, standing together in the storage room "
       "of their village house on a Sunday morning: blue wooden door, shelf of clay pots, sunlit window; clean bare floor, NO stove, fire, "
       "firewood or logs; only these two people; shallow depth of field.")
HANDS = ("Only Ajji's real elderly hands with green glass and gold bangles and a maroon saree edge are seen; no faces, no boy. "
         "The grandmother narrates off-screen in her low elderly female voice.")
def food(i, a, b, frame, act, line, light="Natural morning daylight through a window, real steam, true colours."):
    return {"id": i, "start_ms": a, "end_ms": b, "intention": "Cooking step.",
            "framing": "Vertical photorealistic macro close-up of real food: " + frame,
            "action": act + " " + HANDS, "camera_movement": "Slow macro push-in.", "lighting": light,
            "reference_ids": [], "dialogue": line, "transition": "cut"}
def two(i, a, b, act, line):
    return {"id": i, "start_ms": a, "end_ms": b, "intention": "Reaction.", "framing": TWO,
            "action": act + " Ajji's face is exactly like the reference image, with nothing at all on her face.",
            "camera_movement": "Slow push-in.", "lighting": "Soft Sunday-morning sunlight from the window, warm and natural.",
            "reference_ids": ["duo", "partha"], "dialogue": line, "transition": "cut"}
def spec(name, dur, sb, extra="", who=""):
    d = copy.deepcopy(base)
    d["brief"]["objective"] = "Sunday special: Gowri Ajji makes Karnataka-style chicken donne biryani in a clay pot on a firewood stove for a Sunday morning treat: " + extra
    d["brief"]["verified_claims"] = ["Donne biryani is a Karnataka (Bengaluru) style biryani made with short-grain jeerige sanna (seeraga samba) rice and a ground green masala of mint, coriander and green chillies, served in a leaf cup (donne); no ginger or lemon here."]
    d["visual_direction"]["concept"] = "A happy Sunday morning: Ajji makes a fragrant green donne biryani, old village style, and serves it in areca-leaf cups."
    d["visual_direction"]["setting"] = ("Old village house near Malavalli, Mandya on a Sunday morning: storage room with blue wooden door, clay pots shelf and sunlit window for the two-shots; "
        "a mud firewood stove with a clay pot, a grinding stone and steel bowls only in the food close-ups; no idols, pictures or writing.")
    d["visual_direction"]["continuity"] = ("Exactly one Ajji and exactly one Partha in every people shot, never duplicated. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes, no spectacles. "
        "Partha: LIGHT BLUE half-sleeve shirt, navy shorts.")
    d["output"]["duration_seconds"] = dur
    d["assumptions"] = ["Donne biryani made the usual Karnataka home way, without ginger or lemon; visuals are original."]
    d["storyboard"] = sb
    d["audio"]["voice_direction"] = ("Only two voices. Ajji: natural, affectionate 70-year-old grandmother, warm mature female voice, low and soft, never squeaky. "
        "Partha: natural five-year-old boy, clear, not shrill. Unhurried Mandya Kannada. " + who)
    d["audio"]["music"] = "Warm, happy original Sunday music: soft flute and light percussion, kept low under speech; no singing."
    d["audio"]["ambience"] = "Crackling firewood, gentle sizzle and stirring in the clay pot, grinding stone scrape, morning birds outside; no whoosh."
    d["constraints"] = [c for c in d["constraints"]] + ["Chicken is only handled by Ajji's hands; Partha never touches raw meat, fire or hot vessels."]
    s = json.dumps(d, ensure_ascii=False); assert len(s) < 64000
    for x in sb:
        assert len(x["framing"]) <= 350, (name, x["id"], len(x["framing"]))
    json.dump(d, open(f"spec_bi_{name}.json", "w"), ensure_ascii=False, indent=1)

spec("op1", 10, [
  {**food("a", 0, 3500, "a clay pot of freshly cooked green donne biryani on a mud firewood stove; the clay lid is lifted and thick steam rises over fluffy short-grain rice and chicken pieces",
       "The hands lift the clay lid and steam rolls up.", "ಅಜ್ಜಿ, ಏನ್ ಅಡುಗೆ ಮಾಡ್ತಾ ಇದ್ದೀಯಾ?"),
   "action": "The hands lift the clay lid and steam rolls up. Only Ajji's real elderly hands with green glass and gold bangles are seen; no faces. The little boy Partha asks off-screen in his small child voice."},
  two("b", 3500, 7000, "Ajji, the grandmother, smiles proudly and speaks in her low elderly voice; Partha is silent.", "ಭಾನುವಾರ ಸ್ಪೆಷಲ್, ದೊನ್ನೆ ಬಿರಿಯಾನಿ ಕಂದಾ!"),
  two("c", 7000, 10000, "Partha, the little boy, claps once happily and speaks in his small child voice; Ajji is silent.", "ವಾವ್! ಹೇಗೆ ಮಾಡ್ತೀಯಾ ಹೇಳು ಅಜ್ಜಿ!"),
], "opening", "Partha off-screen shot 1, Ajji shot 2, Partha shot 3.")
spec("p1", 15, [
  food("a", 0, 5000, "on a black village grinding stone, fresh mint leaves, coriander leaves, green chillies, peeled garlic, cinnamon and cloves being ground into a bright green paste",
       "The hands roll the grinding stone and the green masala turns smooth.", "ಪುದೀನ, ಕೊತ್ತಂಬರಿ, ಹಸಿಮೆಣಸು, ಬೆಳ್ಳುಳ್ಳಿ ರುಬ್ಬಿ ಹಸಿರು ಮಸಾಲೆ ಮಾಡ್ಬೇಕು."),
  food("b", 5000, 10000, "small short-grain jeerige sanna rice being rinsed in a steel bowl of water, the water turning milky",
       "The hands rinse the rice gently and drain the water.", "ಜೀರಿಗೆ ಸಣ್ಣ ಅಕ್ಕಿನ ತೊಳೆದು, ಸ್ವಲ್ಪ ಹೊತ್ತು ನೆನೆಸಿಡು."),
  food("c", 10000, 15000, "chicken pieces in a steel bowl with thick curd, turmeric, salt and the green masala",
       "The hands mix the chicken with the curd and masala until coated.", "ಕೋಳಿಗೆ ಮೊಸರು, ಅರಿಶಿನ, ಉಪ್ಪು, ಮಸಾಲೆ ಹಚ್ಚಿ ನೆನೆಯಲಿ."),
], "masala, rice and marinade", "Ajji narrates off-screen in all three shots.")
spec("p2", 15, [
  food("a", 0, 5000, "a clay pot on a mud firewood stove with ghee, cinnamon, cloves, bay leaf and thinly sliced onions frying golden",
       "The hands stir the onions with a wooden ladle until golden.", "ಮಣ್ಣಿನ ಪಾತ್ರೆಲಿ ತುಪ್ಪ, ಚಕ್ಕೆ, ಲವಂಗ, ಈರುಳ್ಳಿ ಹುರಿಯಬೇಕು.", "Warm firelight and morning daylight, real steam, true colours."),
  food("b", 5000, 10000, "the marinated chicken and green masala added to the clay pot on the firewood stove, bubbling and turning deep green",
       "The hands stir the chicken and masala together.", "ಕೋಳಿ ಹಾಕಿ, ಹಸಿರು ಮಸಾಲೆ ಬೆರೆಸಿ, ಚೆನ್ನಾಗಿ ಬೇಯಿಸು.", "Warm firelight and morning daylight, real steam, true colours."),
  food("c", 10000, 15000, "water and the soaked short-grain rice poured into the bubbling green clay pot, then a clay lid placed on top with a few glowing embers on the lid",
       "The hands pour in the rice, cover the pot and set embers on the lid.", "ನೀರು, ಅಕ್ಕಿ ಹಾಕಿ, ಮುಚ್ಚಳ ಮುಚ್ಚಿ, ಸಣ್ಣ ಉರಿಲಿ ದಮ್ ಕೊಡು.", "Warm firelight and morning daylight, real steam, true colours."),
], "frying and dum cooking", "Ajji narrates off-screen in all three shots.")
spec("p3", 15, [
  food("a", 0, 5000, "the clay lid lifted off the pot of finished green donne biryani, thick steam, fluffy separate short-grain rice with tender chicken pieces and fried onions",
       "The hands lift the lid and gently fluff the rice with a ladle.", "ನೋಡು, ಘಮಘಮ ಅನ್ನೋ ಬಿರಿಯಾನಿ ರೆಡಿ!"),
  food("b", 5000, 10000, "two areca-leaf cups (donne) filled with green biryani and a chicken piece, beside a small steel bowl of onion curd raita on a wooden plank",
       "The hands place the second filled leaf cup next to the first.", "ಅಡಿಕೆ ಎಲೆ ದೊನ್ನೆಲಿ, ಈರುಳ್ಳಿ ಮೊಸರು ಬಜ್ಜಿ ಜೊತೆ ಬಡಿಸು."),
  two("c", 10000, 15000, "Partha, the little boy, sniffs the air with a big smile and speaks in his small child voice; Ajji smiles, silent. Nobody eats.", "ಅಬ್ಬಾ! ಭಾನುವಾರ ಬೆಳಿಗ್ಗೆನೇ ಹಬ್ಬ ಅಜ್ಜಿ!"),
], "serving", "Ajji off-screen shots 1-2, Partha on camera shot 3.")
spec("end1", 14, [
  two("a", 0, 4500, "Ajji, the grandmother, strokes Partha's hair and speaks warmly in her low elderly voice; Partha listens.", "ಪುದೀನ, ಬೆಳ್ಳುಳ್ಳಿ ಹೆಚ್ಚು ಹಾಕಿದ್ರೆ ರುಚಿ ಜಾಸ್ತಿ ಕಂದಾ."),
  two("b", 4500, 9000, "Ajji looks at the camera with a warm smile and speaks in her low elderly voice; Partha is silent.", "ಮಕ್ಕಳೇ, ನಿಮ್ಮ ಮನೆಲಿ ಭಾನುವಾರ ಏನ್ ಸ್ಪೆಷಲ್? ಕಾಮೆಂಟ್ ಮಾಡಿ!"),
  two("c", 9000, 11500, "Partha, the little boy, points at the camera and speaks in his small calm child voice; Ajji is silent.", "ಇಷ್ಟ ಆದ್ರೆ ನಮ್ಮ ಪೇಜ್ ಫಾಲೋ ಮಾಡಿ!"),
  two("d", 11500, 14000, "Partha, the little boy, waves happily and speaks in his small calm child voice; Ajji waves too, silent.", "ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!"),
], "ending", "Ajji shots 1-2, Partha shots 3-4.")
print("ok")

