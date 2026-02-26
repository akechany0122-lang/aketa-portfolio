import re

with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

old_qr_overrides = '''/* Specific position overrides (moved inward to avoid page flip zones) */
.qr-bottom-left {
    bottom: 8%;
    left: 12%;
}

.qr-custom-existing {
    /* To be placed exactly at the previous default position, moved inward */
    bottom: 8%;
    right: 12%;
}

.qr-custom-existing-1 {
    /* First of two QR codes at the existing right position */
    bottom: 8%;
    right: calc(12% + 75px);
}

.qr-custom-existing-2 {
    /* Second of two QR codes at the existing right position */
    bottom: 8%;
    right: 12%;
}'''

new_qr_overrides = '''/* Specific precise position overrides */

/* passpeople 8, 12: 画面のテキストと底面を合わせて左下に配置 */
.qr-bottom-left-aligned {
    bottom: 12%;       /* Align with typical text bottom margin */
    left: 8%;          /* Align with typical text left margin */
}

/* ieicon 6, chany 8: 画面のテキストと左の面を合わせて中央の下部に配置 */
.qr-bottom-center-left-aligned {
    bottom: 12%;       /* Align with typical text bottom margin */
    left: 30%;         /* Move towards center but align with a left grid line */
}

/* susi 5, palette 5: 画面のテキストと右の面を合わせて中央の下部に配置 */
.qr-bottom-center-right-aligned-1 {
    bottom: 12%;       /* Align with typical text bottom margin */
    right: calc(30% + 75px); /* Move towards center right, two items */
}

.qr-bottom-center-right-aligned-2 {
    bottom: 12%;
    right: 30%;        /* Second of two items aligned to center right */
}'''

css_content = css_content.replace(old_qr_overrides, new_qr_overrides)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

