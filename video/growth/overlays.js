// Hook (top band, first seconds) + save/tag pill (end) overlays, 1080x1920 transparent.
// usage: node overlays.js <outdir>
const { chromium } = require('playwright');
const out = process.argv[2];
const css = `html,body{margin:0;background:transparent}body{width:1080px;height:1920px;overflow:hidden;position:relative}
.sh{text-shadow:0 0 5px #3a1400,0 0 5px #3a1400,3px 4px 8px rgba(0,0,0,.9)}
.hook{position:absolute;left:50%;transform:translateX(-50%);top:120px;white-space:nowrap;text-align:center;
 background:linear-gradient(180deg,rgba(192,57,43,.93),rgba(150,35,25,.93));border:5px solid #ffd23f;border-radius:30px;padding:10px 34px 16px;box-shadow:0 8px 22px rgba(0,0,0,.5)}
.h1{font-family:'Noto Serif Kannada';font-weight:700;font-size:60px;color:#fff8e7}
.h2{font-family:'DejaVu Serif';font-weight:700;font-size:30px;color:#ffe6a8;margin-top:2px}
.save{position:absolute;left:50%;transform:translateX(-50%);top:1010px;white-space:nowrap;text-align:center;
 background:rgba(255,248,231,.95);border:5px solid #c0392b;border-radius:40px;padding:10px 34px 16px;box-shadow:0 8px 22px rgba(0,0,0,.45)}
.s1{font-family:'Noto Sans Kannada';font-weight:700;font-size:44px;color:#7a1f12}`;
const hook = (kn, en) => `<div class="hook"><div class="h1 sh">${kn}</div><div class="h2">${en}</div></div>`;
const save = (t) => `<div class="save"><div class="s1">${t}</div></div>`;
const pages = {
  hook_kashaya: hook('ಶೀತಕ್ಕೆ ಅಜ್ಜಿಯ ಮನೆ ಮದ್ದು ☕', "Ajji's winter cold remedy"),
  hook_murukku: hook('ಬೆಣ್ಣೆ ಮುರುಕು – ಕುರುಕುರು! 😋', 'Crispy butter murukku'),
  hook_saaru: hook('ಮಳೆಗಾಲಕ್ಕೆ ಬಿಸಿ ಮೆಣಸಿನ ಸಾರು 🍲', 'Hot pepper rasam for rainy days'),
  hook_temple: hook('ಹನುಮಾನ್ ಚಾಲೀಸಾ ಯಾಕೆ ಹೇಳಬೇಕು? 🙏', 'Why chant the Hanuman Chalisa?'),
  hook_mudde: hook('ಮಂಡ್ಯದ ಶಕ್ತಿ ಊಟ – ರಾಗಿ ಮುದ್ದೆ! 💪', "Mandya's power meal – Ragi Mudde"),
  hook_mudde2: hook('ರಾಗಿ ಮುದ್ದೆ + ಬಸ್ಸಾರು – ಅಜ್ಜಿ ಸ್ಟೈಲ್! 💪', 'Ragi Mudde & Basaru, the Mandya way'),
  hook_avare: hook('ಅವರೆಕಾಳು ಸೀಸನ್ – ಹಿತಕಿದ ಅವರೆ ಸಾರು! 😋', 'Avarekalu season – Hitakida Avare Saaru'),
  hook_uppittu: hook('ಅವರೆ ಸೀಸನ್ ಸ್ಪೆಷಲ್ – ಅವರೆ ಉಪ್ಪಿಟ್ಟು! 😋', 'Avarekalu season – Hitakida Avare Uppittu'),
  hook_kathe: hook('ಅವರೆಕಾಯಿ ಚಳಿಗಾಲದಲ್ಲಿ ಮಾತ್ರ ಯಾಕೆ? 🤔', 'Why is avarekai only a winter thing?'),
  save_kathe: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಈ ಕಥೆ ಹೇಳಿ ❤️'),
  hook_madappa: hook('ಮಾದಪ್ಪ ಯಾಕೆ ಬೆಟ್ಟದಲ್ಲಿದ್ದಾರೆ? 🙏', 'Why does Madappa live on the hill?'),
  save_madappa: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಮಾದಪ್ಪನ ಕಥೆ ಹೇಳಿ 🪔'),
  hook_tomato: hook('ಕಲ್ಲಲ್ಲಿ ಜಜ್ಜಿದ ಟೊಮೆಟೊ ಸಾರು! 🍅', 'Stone-crushed tomato saaru, Ajji style'),
  save_recipe: save('📌 ಸೇವ್ ಮಾಡಿ · ನಿಮ್ಮ ಅಜ್ಜಿಗೆ ಟ್ಯಾಗ್ ಮಾಡಿ ❤️'),
  save_temple: save('📌 ಸೇವ್ ಮಾಡಿ · ಮನೆಯವರಿಗೆ ಶೇರ್ ಮಾಡಿ 🙏'),
  hook_rayaru: hook('ಓದೋಕೆ ಬರದ ಹುಡುಗ ಪತ್ರ ಓದಿದ! 🙏', 'Guru Raghavendra Swamy story for kids'),
  hook_dhanur: hook('1 ದಿನದ ಪೂಜೆ = 1000 ವರ್ಷ ಪುಣ್ಯ! 🪔', 'Dhanurmasa: why we wake before dawn'),
  save_dhanur: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಧನುರ್ಮಾಸದ ಕಥೆ ಹೇಳಿ 🪔'),
  hook_shani: hook('ಶನಿ ಅಂದ್ರೆ ಭಯ ಯಾಕೆ? 🪔', 'Who is Shani? Ajji explains'),
  hook_dw: hook('ಏಕಾದಶಿ ಉಪವಾಸ ಹೇಗೆ ಮುಗಿಸ್ಬೇಕು? 🍃', 'ದ್ವಾದಶಿ ಪಾರಣೆ · ಸೋಮವಾರ ಡಿಸೆಂಬರ್ 21'),
  save_dw: save('📌 ಸೇವ್ ಮಾಡಿ · ದ್ವಾದಶಿ ದಿನ ಉಪಯೋಗ ಆಗುತ್ತೆ 🍃'),
  hook_dt: hook('ಮೂರು ದೇವರು ಮಕ್ಕಳಾದ ಕಥೆ! 🙏', 'ದತ್ತ ಜಯಂತಿ · ಬುಧವಾರ ಡಿಸೆಂಬರ್ 23'),
  save_dt: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ದತ್ತಾತ್ರೇಯರ ಕಥೆ ಹೇಳಿ 🙏'),
  hook_hm: hook('ಚಳಿಗೆ ಕೆಮ್ಮು? ಅಜ್ಜಿ ಮದ್ದು! 🥛', 'ಅರಿಶಿನ · ಮೆಣಸು · ಬೆಲ್ಲದ ಹಾಲು'),
  save_hm: save('📌 ಸೇವ್ ಮಾಡಿ · ಚಳಿಗಾಲಕ್ಕೆ ಉಪಯೋಗ ಆಗುತ್ತೆ ❄️'),
  hook_wr: hook('2026 ನಮ್ಮ ವರ್ಷ! ❤️', 'ನಿಮ್ಮ ಪ್ರೀತಿಗೆ ಧನ್ಯವಾದ 🙏'),
  save_wr: save('📌 ಸೇವ್ ಮಾಡಿ · 2027ರಲ್ಲೂ ಜೊತೆಗಿರಿ ✨'),
  hook_ml: hook('ಮದ್ದೂರು = ಮದ್ದುಗುಂಡುಗಳ ಊರು? 🤔', 'ನಮ್ಮ ಮಳವಳ್ಳಿ · ಮದ್ದೂರು ಸ್ಪೆಷಲ್'),
  save_ml: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಂಡ್ಯದವರಿಗೆ ಶೇರ್ ಮಾಡಿ 🙏'),
  hook_d1: hook('ಇವರೇ ನಮ್ಮ ಗೌರಿ ಅಜ್ಜಿ & ಪಾರ್ಥ! 👋', 'ದಿನ 1 · ನಮ್ಮ ಪರಿಚಯ'),
  save_d1: save('📌 ಫಾಲೋ ಮಾಡಿ · ದಿನಾ ಹೊಸ ಕಥೆ 🙏'),
  hook_r01: hook('ಇದು ಮೂಢನಂಬಿಕೆನಾ? 🤔', 'ಹಿರಿಯರ ಪದ್ಧತಿ ಹಿಂದಿನ ಕಾರಣ'),
  save_r01: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ತೋರಿಸಿ 🙏'),
  hook_r02: hook('ಅಜ್ಜಿ ಅಡುಗೆ ಮನೆ ಎಷ್ಟು ದಿನ ಓಪನ್? 😄', 'ಸೋಮವಾರದಿಂದ ಭಾನುವಾರ…'),
  save_r02: save('📌 ಸೇವ್ ಮಾಡಿ · ಅಜ್ಜಿಗೆ ಶೇರ್ ಮಾಡಿ ❤️'),
  hook_r03: hook('ಹೆಲಿಕಾಪ್ಟರ್ ಹೇಗೆ ಹಾರುತ್ತೆ? 🚁', 'ಅಜ್ಜಿಯ ಸುಲಭ ವಿಜ್ಞಾನ'),
  save_r03: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ತೋರಿಸಿ 🚁'),
  hook_r04: hook('ನಮ್ಮಜ್ಜಿ ಒಬ್ಬರೇ… ಎಷ್ಟು ಕೆಲಸ! ❤️', 'ಅಡುಗೆ · ಡಾಕ್ಟರ್ · ಟೀಚರ್ · ಕಥೆ'),
  save_r04: save('📌 ನಿಮ್ಮ ಅಜ್ಜಿಗೆ ಶೇರ್ ಮಾಡಿ ❤️'),
  hook_r05: hook('ಅಜ್ಜಿಯ ದಿನ ಬೆಳಗ್ಗೆ 5 ಗಂಟೆಗೆ ಶುರು! 🌅', 'ಅಜ್ಜಿಯ ಅಡುಗೆ ಮನೆಯ ಒಂದು ದಿನ'),
  save_r05: save('📌 ಅಮ್ಮ, ಅಜ್ಜಿಗೆ ಶೇರ್ ಮಾಡಿ ❤️'),
  hook_r06: hook('500 ಜನಕ್ಕೆ ಒಂದೇ ರಾತ್ರಿ ಅಡುಗೆ! 😲', 'ಅಜ್ಜಿಯ ಮದುವೆ ಊಟದ ನೆನಪು'),
  save_r06: save('📌 ಸೇವ್ ಮಾಡಿ · ಕುಟುಂಬಕ್ಕೆ ಶೇರ್ ಮಾಡಿ 🙏'),
  hook_r07: hook('ಒಗ್ಗರಣೆಯ ಚಟಪಟ ಹಾಡು! 🔥', 'ಅಜ್ಜಿಯ ಅಡುಗೆ ಕಲೆ'),
  save_r07: save('📌 ಸೇವ್ ಮಾಡಿ · ಅಡುಗೆ ಮಾಡುವಾಗ ನೆನಪಿಡಿ 🍲'),
  hook_r08: hook('ಅಜ್ಜಿಯ ಹಳ್ಳಿ ಚಿಕನ್ ಪಲಾವ್! 🍗', 'ಭಾನುವಾರದ ಸ್ಪೆಷಲ್'),
  save_r08: save('📌 ರೆಸಿಪಿ ಸೇವ್ ಮಾಡಿ · ಭಾನುವಾರ ಮಾಡಿ 🍲'),
  hook_r12: hook('ಸಾಯೋವಾಗಲೂ ದಾನ ಮಾಡಿದ ಕರ್ಣ! 🙏', 'ಮಹಾಭಾರತದ ಕಥೆ · ಅಜ್ಜಿ ಹೇಳ್ತಾರೆ'),
  save_r12: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಕಥೆ ತೋರಿಸಿ 🙏'),
  hook_r13: hook('ಅರ್ಜುನನಿಗಾಗಿ ಇಟ್ಟಿದ್ದ ಅಸ್ತ್ರ! ⚡', 'ಕರ್ಣನ ಶಕ್ತಿ ಅಸ್ತ್ರದ ಕಥೆ'),
  save_r13: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಕಥೆ ತೋರಿಸಿ 🙏'),
  hook_r14: hook('ಮಾತಾಡಿದ ಬಾಣ! 🐍', 'ಕರ್ಣ ಮತ್ತು ನಾಗಾಸ್ತ್ರದ ಕಥೆ'),
  save_r14: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಕಥೆ ತೋರಿಸಿ 🙏'),
  hook_r15: hook('ಶತ್ರುವನ್ನೇ ಹೊಗಳಿದ್ರು! 🏹', 'ಕರ್ಣನ ಬಾಣದ ಶಕ್ತಿ'),
  save_r15: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಕಥೆ ತೋರಿಸಿ 🙏'),
  hook_kva: hook('ಕರ್ಣ vs ಅರ್ಜುನ 🏹', 'ಕುರುಕ್ಷೇತ್ರದ ಅಂತಿಮ ಸಮರ'),
  save_kva: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ಕಥೆ ತೋರಿಸಿ 🙏'),
  hook_res: hook('ಪಾರ್ಥನ ಹೊಸ ವರ್ಷದ ಶಪಥ 😂', 'ಎಷ್ಟು ಹೊತ್ತು ಉಳೀತು?'),
  save_res: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ತೋರಿಸಿ 😄'),
  hook_r16: hook('ಗಲಾಟೆ ಮಧ್ಯೆ ಗಮನ! 👨‍🍳', 'ನಿನ್ನ ಕೆಲಸ ನೀನು ಮಾಡು'),
  save_r16: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ತೋರಿಸಿ 🙏'),
  hook_d02: hook('ಅಜ್ಜಿ ತೆಗೆದ ಫೋಟೋ! 📱😂', 'ಅಜ್ಜಿ ಮೊಬೈಲ್ ಕಲಿತ ಕಥೆ'),
  save_d02: save('📌 ಸೇವ್ ಮಾಡಿ · ಅಜ್ಜಿಗೆ ತೋರಿಸಿ 😂'),
  hook_d05: hook('ಅಜ್ಜಿಯ ಬಾಲ್ಯದ ನೆನಪು 🥹', 'ಕಾಗದದ ದೋಣಿ, ಮಾವಿನ ಉಯ್ಯಾಲೆ'),
  save_d05: save('📌 ಸೇವ್ ಮಾಡಿ · ಅಜ್ಜಿಗೆ ತೋರಿಸಿ ❤️'),
  hook_ny27: hook('ಅಜ್ಜಿಗೆ ವಿಶ್ ಮಾಡಿ, ಆಶೀರ್ವಾದ ಪಡೆಯಿರಿ 🙏', 'ಹೊಸ ವರ್ಷ 2027 🎉'),
  save_ny27: save('💬 ಕಮೆಂಟ್‌ನಲ್ಲಿ ಅಜ್ಜಿಗೆ ವಿಶ್ ಮಾಡಿ 🎉'),
  hook_kob: hook('ಸುಟ್ಟ ಕೊಬ್ಬರಿ ಬಜ್ಜಿ 🔥🥥', 'ಮಂಡ್ಯ ಹಳ್ಳಿ ಸ್ಟೈಲ್'),
  save_kob: save('📌 ಸೇವ್ ಮಾಡಿ · ಅಮ್ಮನಿಗೆ ಶೇರ್ ಮಾಡಿ 🥥'),
  hook_hrt: hook('ನಿಮ್ಮ ಹೃದಯ ಚೆನ್ನಾಗಿರಬೇಕಾ? ❤️', 'ಅಜ್ಜಿಯ ಸರಳ ಸಲಹೆ'),
  save_hrt: save('📌 ಸೇವ್ ಮಾಡಿ · ಅಪ್ಪ ಅಮ್ಮನಿಗೆ ಶೇರ್ ಮಾಡಿ ❤️'),
  hook_ny: hook('ಹೊಸ ವರ್ಷ ಎರಡು ಸಲನಾ? 🤔', 'ಜನವರಿ 1 · ಯುಗಾದಿ'),
  save_ny: save('📌 ಸೇವ್ ಮಾಡಿ · ಎಲ್ಲರಿಗೂ ಶುಭಾಶಯ ಶೇರ್ ಮಾಡಿ 🎉'),
  hook_sk: hook('ಎಳ್ಳು ಬೆಲ್ಲದ ಗುಟ್ಟು ಗೊತ್ತಾ? 🌾', 'ಸಂಕ್ರಾಂತಿ ಸ್ಪೆಷಲ್'),
  save_sk: save('📌 ಸೇವ್ ಮಾಡಿ · ಎಲ್ಲರಿಗೂ ಎಳ್ಳು ಬೆಲ್ಲ ಶೇರ್ ಮಾಡಿ 🌾'),
  hook_xm: hook('ಕ್ರಿಸ್ಮಸ್ ಅಂದ್ರೆ ಏನು? 🎄', 'ಅಜ್ಜಿ ಹೇಳೋ ಸುಂದರ ಕಥೆ ✨'),
  save_xm: save('📌 ಸೇವ್ ಮಾಡಿ · ಎಲ್ಲರಿಗೂ ಶುಭಾಶಯ ಶೇರ್ ಮಾಡಿ 🎄'),
  hook_eu: hook('ಏಕಾದಶಿ ಉಪವಾಸ ಯಾಕೆ? 🤔', 'ಪದ್ಧತಿ · ವಿಜ್ಞಾನ · ಎಚ್ಚರಿಕೆ'),
  save_eu: save('📌 ಸೇವ್ ಮಾಡಿ · ಉಪವಾಸ ಮಾಡೋರಿಗೆ ಶೇರ್ ಮಾಡಿ 🙏'),
  hook_shani2: hook('ರಾಜನಿಗೂ ಶನಿ ಕಾಟ! 👑', 'ಶನಿ ಮಹಾತ್ಮೆ · ಭಾಗ 2'),
  save_shani: save('📌 ಸೇವ್ ಮಾಡಿ · ಶನಿವಾರ ಮಕ್ಕಳಿಗೆ ಈ ಕಥೆ ಹೇಳಿ 🪔'),
  hook_sh3: hook('ರಾಜ ಗಾಣದ ಮನೆಯಲ್ಲಿ! 🪔', 'ಶನಿ ಮಹಾತ್ಮೆ · ಭಾಗ 3'),
  save_sh3: save('📌 ಸೇವ್ ಮಾಡಿ · ಶನಿವಾರ ಮಕ್ಕಳಿಗೆ ಈ ಕಥೆ ಹೇಳಿ 🪔'),
  hook_av: hook('10 ನಿಮಿಷದ ತಿಂಡಿ! ⏰', 'ಶನಿವಾರದ ಅವಸರಕ್ಕೆ · ಅವಲಕ್ಕಿ ಒಗ್ಗರಣೆ'),
  save_av: save('📌 ಸೇವ್ ಮಾಡಿ · ಅವಸರದ ಬೆಳಿಗ್ಗೆಗೆ ⏰'),
  hook_ig: hook('ಅಜ್ಜಿ ಕಾಲದಲ್ಲಿ Instagram ಇತ್ತಾ? 😂', 'ಅಜ್ಜಿ–ಪಾರ್ಥ ಕಾಮಿಡಿ'),
  save_ig: save('📌 ಸೇವ್ ಮಾಡಿ · ಅಜ್ಜಿಗೆ ಶೇರ್ ಮಾಡಿ 😄'),
  hook_koli: hook('ಭಾನುವಾರದ ಬಾಡೂಟ! 🍗', 'Sunday special: country chicken curry + ragi mudde'),
  save_koli: save('📌 ಸೇವ್ ಮಾಡಿ · ಈ ಭಾನುವಾರ ಮಾಡಿ 😋'),
  hook_chir: hook('ಪುಟ್ಟ ಚಿರಸ್ವಿಗೆ ನಿಮ್ಮ ಸಹಾಯ ಬೇಕು 🙏', 'Baby Chirasvi needs your help'),
  save_chir: save('🙏 ಶೇರ್ ಮಾಡಿ · ಸಹಾಯ ತಲುಪಲಿ ❤️'),
  hook_550: hook('550 ಫಾಲೋವರ್ಸ್! ಧನ್ಯವಾದ 🎉', 'Thank you for 550 followers!'),
  save_550: save('❤️ ಫಾಲೋ ಮಾಡಿ · ಮುಂದಿನ ಗುರಿ 1000!'),
  hook_750: hook('750 ಫಾಲೋವರ್ಸ್! ಧನ್ಯವಾದ 🎉', 'Thank you for 750 followers!'),
  save_750: save('❤️ ಫಾಲೋ ಮಾಡಿ · ಮುಂದಿನ ಗುರಿ 1000!'),
  hook_rayaru6: hook('ವೆಂಕಟನಾಥ ರಾಯರಾದ ಕಥೆ 🙏', 'Rayaru stories, Part 3'),
  save_rayaru6: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ರಾಯರ ಕಥೆ 🙏'),
  hook_ar: hook('ಸಬ್ಬಸಿಗೆ ಅಕ್ಕಿ ರೊಟ್ಟಿ 🌿', 'Crispy dill akki rotti for breakfast'),
  save_ar: save('📌 ಸೇವ್ ಮಾಡಿ · ನಾಳೆ ತಿಂಡಿಗೆ ಮಾಡಿ 😋'),
  hook_vk: hook('ವೈಕುಂಠ ದ್ವಾರ ಯಾಕೆ ತೆಗೀತಾರೆ? 🪔', 'ನಮ್ ಮಂಡ್ಯ ಜಿಲ್ಲೆ · ಶ್ರೀರಂಗಪಟ್ಟಣ ಸ್ಪೆಷಲ್'),
  save_vk: save('📌 ಸೇವ್ ಮಾಡಿ · ಮಕ್ಕಳಿಗೆ ತೋರಿಸಿ 🙏'),
  save_rayaru: save('📌 ಸೇವ್ ಮಾಡಿ · ಗುರುವಾರ ಮಕ್ಕಳಿಗೆ ರಾಯರ ಕಥೆ ಹೇಳಿ 🙏'),
  hook_rayaru2: hook('ಬ್ರಿಟಿಷ್ ಅಧಿಕಾರಿಗೂ ರಾಯರ ದರ್ಶನ! 🙏', 'Rayaru stories, Part 2'),
  hook_rayaru3: hook('ಬೆಂಕಿಗೆ ಹಾಕಿದ ಹಾರ ಇನ್ನೂ ಹೊಳೀತು! 🔥', 'Rayaru stories, Part 3'),
  hook_rayaru4: hook('ಕಮಂಡಲದ ನೀರಿಗೆ ಮಗು ಎದ್ದಿತು! 🙏', 'Rayaru stories, Part 4'),
  hook_upsaaru: hook('ಮಂಡ್ಯ ಸ್ಟೈಲ್ ನುಗ್ಗೆಸೊಪ್ಪಿನ ಉಪ್ಸಾರು 🍲', 'Mudde + bele nugge soppu upsaaru'),
  hook_rayaru5: hook('ಶ್ರೀರಾಮ ಕೂತಿದ್ದ ಕಲ್ಲೇ ಬೃಂದಾವನ! 🙏', 'Rayaru stories, Part 5'),
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, h] of Object.entries(pages)) {
    await p.setContent(`<style>${css}</style>${h}`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `${out}/${k}.png`, omitBackground: true });
  }
  await b.close();
})();
