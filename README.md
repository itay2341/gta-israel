# gta-israel

גרסת הבסיס שנבדקה היא פרויקט **City Sample** של Epic Games עם המפה **Small_City_LVL** ב־Unreal Engine **5.8.4** על Windows. ההליכה, הכניסה לרכב והנהיגה עבדו בתחנת פריז. בנקודת הבסיס כל מערכות המשחק האלה מגיעות מהדוגמה של Epic.

## שחזור Small City

1. מתקינים את Unreal Engine 5.8.4 דרך Epic Games Launcher. בתחנת הניסוי השתמשנו ב־NVIDIA L4, בזיכרון של 64GB ובדיסק של 500GB. ההורדה הייתה 96GB וההתקנה השתמשה גם בשטח זמני.
2. נכנסים לחשבון Epic ומוסיפים לספרייה את [City Sample מאת Epic Games](https://www.fab.com/listings/4898e707-7855-404b-af0e-a505ee690e68).
3. ב־Launcher בוחרים **Develop → Fab → My Library → City Sample → Create project**. בוחרים את התקנת 5.8, נותנים לפרויקט את השם `CitySample` ובוחרים תיקיית יעד. בתחנת פריז היעד היה `C:\Users\user\Documents\Unreal Projects`.
4. ממתינים לסיום יצירת הפרויקט, כולל העתקת התיקיות `Binaries`, ‏`Config` ו־`Content`. פותחים את `CitySample/CitySample.uproject` וממתינים להכנת השיידרים הראשונית.
5. בעורך לוחצים **Ctrl+O**, בוחרים **Content → Map → Small_City_LVL** ולוחצים **Play**. הולכים עם **WASD**, ניגשים לדלת הנהג ברכב חונה ולוחצים **C**. בנהיגה **W** מאיץ, **S** בולם ו־**A/D** מפנים את ההגה.

השחזור משתמש בהפצת 5.8 ש־Epic מספקת דרך Fab. המאגר שומר את הקבצים שיצרנו ואת הוראות ההקמה. את נכסי העיר מקבלים מחשבון Epic. [מדריך City Sample](https://dev.epicgames.com/documentation/en-us/unreal-engine/city-sample-project-unreal-engine-demonstration)

## ניסוי כיכר דיזנגוף

בתיקיית [Maps/Dizengoff](Maps/Dizengoff/README.md) נמצאים נתוני OpenStreetMap, המודל, תמונת תצוגה והסקריפטים ליצירת המפה, לייבוא שלה לתבנית Third Person ולאריזת גרסת Windows. זהו ניסוי נפרד ואפשר לשחזר את Small City בלעדיו. נתוני המפה © תורמי OpenStreetMap. [ייחוס ורישיון](https://www.openstreetmap.org/copyright)
