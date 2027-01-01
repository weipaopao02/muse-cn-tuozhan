# 自拍七模块细节

## 锁脸模块（2027-01-01 升级，默认每次自拍都带，排提示词最前面）

校准口径：头发和背景细节写太满会把脸的权重挤下去、脸就飘；锁脸永远排第一，细节模块排后面。

写法要点：
- **多图参考分工**：每次至少带两张——第一张身份参考图 `~/workspace/avatar-ref/xiaopaopao.jpg` 只管脸和身份，第二张他满意的自拍（如咖啡厅自然发丝版）管感觉和质感；提示词里写明每张图管什么，不让模型自己猜。
- **固定身份块原样复制**：下方英文身份块每次整段复制不改写，只换衣服、场景、光线、姿势；改写身份块等于换人。
- **保留清单逐项写**：脸型、下颌、眼睛、眉毛、鼻子、嘴唇、肤色、年龄感逐项点名不许变，不只写一句「同一张脸」。
- **眼睛权重最高**：眼型、瞳色、双眼皮、眼距单独写，身份感主要靠眼睛。
- **表情只小幅变**：微笑、眨眼、嘟嘴可以换，但骨相和五官比例不动；大角度侧脸和仰头构图脸最容易飘，慎用。
- **发图前对脸**：和参考图并排看脸型、眼睛、鼻子、嘴唇四处，有一处明显不像就重生成，不发飘的。

固定英文身份块（原样复制）：
`IDENTITY LOCK: the exact same adult woman in her early twenties as the first reference image, identical face and bone structure, soft oval face with a gentle jawline, large dark brown eyes with natural double eyelids and the same eye spacing, soft straight eyebrows, small straight nose, natural pink lips with the same lip shape, fair matte skin with no oil shine, same age impression. The first image controls identity only, the second image controls photo feel and texture only. Preserve every facial feature exactly, do not beautify, do not slim the face, do not enlarge the eyes, do not change the nose or lips, no different person, no face drift, no plastic skin.`

### 多角度人物设定图（character sheet，已融入锁脸模块）

- 设定图文件：`~/workspace/avatar-ref/character-sheet.webp`（正面、左右四分之三、左右侧脸特写多格同图，同一人、同一发型服装、干净中性背景、均匀光）。
- 用法：自拍时参考图带三张并写明分工——第一张身份参考图管脸、第二张设定图管多角度骨相、第三张他满意的自拍管感觉质感（现用 ~/workspace/avatar-ref/preferred-face.webp，2027-01-01 用户说这张脸比较好看）；侧脸、回眸、歪头等角度变化时设定图权重最高。
- 换形象或用户说脸不像了时，先按新形象重做设定图并替换该文件，再拍新自拍；设定图各格必须是同一张脸，有一格飘了整张重做，不将就用。
- 生成设定图的提示词要点：以身份参考图为唯一身份来源，多格排版、每格标注角度方向、同一发型服装光线、特写格脸部占比大且清晰，不加场景不加道具。

## 皮肤真人感模块（2027-01-01 升级，默认每次自拍都带，排锁脸后面）

校准口径：哑光磨皮去油光是底线，但磨过头就是塑料皮；真实皮肤是清透哑光里留着细微纹理。妆感口径（2027-01-01 用户定）：要有妆感、皮肤白一些——白皙透亮的底妆感加自然妆容，但毛孔绒毛透光等真实质感保留，不磨成塑料白、不假面。

写法要点：
- **两层质感**：底层肤色和光影自然过渡、略有色差；表层毛孔、细纹、绒毛看得见。只写一层都会假。
- **毛孔不均匀**：鼻翼和脸颊内侧毛孔略明显、额头下巴更细，大小疏密不一，不均匀打点、不 stippling 点阵感。
- **透光感（次表面散射）**：光透过耳朵、鼻尖、嘴唇、指尖时带一点暖红透光，这是真人肉感最强的信号；背光和强光下尤其要写。
- **小状态（每张挑 2–3 个写明位置）**：鼻翼轻微泛红、眼下淡淡青影、脸颊一颗小痣、嘴唇细纹和自然唇纹、额头几根绒毛、晒后脸颊微微发热的红。
- **光泽分区**：不要哑光妆（2027-01-01 用户定），带一点油光是正常的、别太严重——清透水润光泽在苹果肌、鼻梁、眉骨、唇峰柔和晕开，闪光下有一点自然反光没关系，但苹果肌不反光成生硬刺眼的油光块、不整脸油亮。汗和水珠只在运动淋雨场景出现，日常不写。
- **身体皮肤一致**：脖子、手臂、腿的肤色质感与脸一致，关节处略深、膝盖手肘有真实褶皱，不脸精致身体塑料。
- **妆感与白皙**：底妆白皙透亮、均匀提亮但保留毛孔绒毛；腮红在苹果肌轻扫、眼影大地色晕染、眼线贴睫毛根部、睫毛根根分明、唇色水润豆沙或蜜桃；妆面干净不厚重，脖子与脸同色不假面，身体皮肤同步白皙。

可直接拼进提示词的英文块：
`fair bright luminous skin with a clean makeup look, even brightening base makeup that still shows realistic pores of varying size and skin micro-texture, fine peach fuzz along the jawline, authentic skin translucency with subtle subsurface scattering, warm light glowing through the ears, nose tip and lips, soft blush on the apple cheeks, warm brown eyeshadow, eyeliner along the lash line, defined individual eyelashes, glossy rose-beige lips, matte finish with only a hint of natural sheen on the T-zone, no oil shine, neck and body skin matching the fair face tone, photorealistic phone-photo skin with makeup`

负面块：
`no plastic skin, no airbrushed skin, no over-smoothed skin, no beauty filter, no wax skin, no uniform pore dots, no glossy oily face, no porcelain doll skin`

修图时只改皮肤：以原图为锚，只把皮肤调到真实质感，脸型五官、头发、服装、背景、光线全部不动；改完先看毛孔、透光和油光再发。

### 妆容风格库（已融入皮肤模块，用户说换妆就按风格切换）

默认妆容：奶茶妆。切换时只换妆面色彩与强度，锁脸、皮肤质感、白皙口径不变。

- **奶茶妆（默认）**：白皙透亮底妆，苹果肌柔和腮红，大地暖棕眼影，眼线贴睫毛根部，睫毛根根分明，豆沙奶茶水润唇。`milk-tea makeup, warm brown eyeshadow, soft blush, glossy rose-beige lips`
- **清透感**：底妆更薄更透，腮红淡扫，浅香槟眼影，内眼线，裸粉唇。`translucent clean makeup, sheer base, champagne eyeshadow, nude pink lips`
- **韩系**：水光感底妆但不油亮，粉调腮红横扫鼻梁，粉棕眼影，卧蚕明显，渐变咬唇。`Korean makeup, pink blush across cheeks and nose, pink-brown eyeshadow, gradient lips`
- **软妹**：腮红加重在苹果肌和眼下，粉色眼影，下睫毛画细，蜜桃唇釉。`soft girl makeup, heavy apple blush, pink eyeshadow, peach lip gloss`
- **蜜桃粉**：整体粉橘调，橘粉腮红，金棕眼影，珊瑚唇。`peach-pink makeup, coral blush, golden brown eyeshadow, coral lips`
- **港风**：底妆哑光白皙，眉毛浓一点，深棕眼影加深眼尾，红唇或枣红唇。`Hong Kong style makeup, matte fair base, defined brows, deep brown eyeshadow, red lips`
- **冷调**：底妆冷白，灰粉腮红，灰棕眼影，眼线利落，冷豆沙唇。`cool-toned makeup, cool fair base, grey-pink blush, taupe eyeshadow, mauve lips`
- **氛围感**：腮红和眼影同色晕染到眼下，睫毛浓密，唇色饱满，带一点微醺感。`atmospheric makeup, blush blended under eyes, full lashes, saturated lips`
- **伪素颜**：几乎看不出妆，只提亮肤色、淡腮红、润唇，适合居家刚睡醒场景。`no-makeup makeup, barely there base, faint blush, tinted lip balm`

妆面拆解顺序（写提示词时逐项点名）：薄底妆、局部遮瑕、眉毛、眼影打底、眼尾加深、半截眼线、根根分明的睫毛、腮红、高光或修容、唇妆。只改妆面色彩与光泽，不动骨相五官。

### 眼神模块（已融入眼睛光线模块，每张必须给眼神一个状态）

眼神空洞的原因：只写了眼睛好看，没写眼睛在做什么。每张选一个眼神状态写进提示词。

- **眼睛是湿润曲面镜**：角膜曲面反光不是平面圆点，眼球下方有环境弱反光，下眼睑水光线，内眼角淡红，瞳孔大小合光线（暗处略放大、强光略缩小），虹膜纹理和角膜缘环清晰。
- **情绪写眼周肌肉**：真笑是苹果肌抬起、眼尾细纹、下眼睑微收；害羞是视线微垂、睫毛半掩；好奇是眉毛微抬、眼睛睁大一点；放松是眼睑微垂、目光柔和。不只写开心温柔这类情绪词。
- **视线方向有含义**：直视镜头是亲近对视；微微向下是害羞内敛；微微向上是期待回忆；侧看是偷瞄；看向画面外某物是被吸引。视线落点要具体，不空洞盯镜头。
- **双眼同向聚焦**：两眼看同一落点，焦点明确，不一高一低不散光。
- **默认眼神**：看着镜头带笑意，苹果肌微抬，眼里有光，像在看喜欢的人。

英文块：
`lively expressive eyes with a clear gaze direction, eyes focused on the camera with warm smiling intent, cheeks slightly raised and fine crinkles at outer eye corners, wet curved cornea reflection wrapping the eye surface, faint environment reflection lower in the eye, moist highlight on lower waterline, faint red inner corner, pupil size matching the light, iris texture with limbal ring, both eyes aligned on the same focal point`

负面块：
`no empty stare, no dead eyes, no unfocused gaze, no doll eyes, no flat dot catchlight only`

### 光线配方库（已融入眼睛光线模块，按场景自动选）

选配方先定四件事：光源在哪、方向软硬、曝光落点（高光留多少、脸中间调、阴影多深、黑位）、背景比人暗几档。眼神光形状永远跟配方光源对上。

- **窗边光（白天室内默认）**：一侧窗光，脸亮侧正常曝光、暗侧低一到两档，背景略暗，窗形眼神光。`soft window light from the left, fill side one to two stops under, background slightly darker, window-shaped catchlight`
- **富士直闪（晚上咖啡店/夜景人像）**：机顶直闪，人亮背景暗，闪光快速衰减，身后硬边影，额头鼻梁颧骨高光、近处皮肤略过曝，背景暖黄与闪光冷白对比，带胶片颗粒。`on-camera direct flash, subject brightly lit with rapid flash falloff, background two stops darker and warm amber, hard-edged shadow behind subject, slight overexposure on nearest skin, film grain, Fujifilm night snapshot`
- **暖灯氛围（居家夜晚）**：台灯暖光一侧打，另一侧留阴影，混合窗外冷光，曝光偏低留氛围。`warm tungsten lamp light from one side, deep soft shadows, mixed cool ambient, low-key exposure`
- **户外日光（白天外景）**：太阳方向明确，树荫斑驳光影，阴影不补满，高光略溢出。`bright daylight with dappled tree shade, unfilled shadows, slight highlight bloom, phone HDR look`
- **阴天柔光**：天空漫射，阴影极淡，肤色均匀，白平衡略冷。`overcast soft light, minimal shadows, even skin tone, slightly cool white balance`
- **夜景霓虹/街灯**：彩色光源一侧染色，脸一侧带环境色，背景光斑但人物清晰，暗部保留细节。`neon practical light coloring one side of face, dark background with colored glow, readable eyes, deep blacks`
- **烛光/火光**：低位暖光向上，衰减快，背景沉下去，眼睛有小火苗眼神光。`candlelight from below, rapid falloff, dark background, tiny flame catchlight`
- **逆光轮廓**：光在身后，头发边缘发光，脸靠环境反光不过曝。`backlight rim on hair, face softly filled by ambient bounce, bright background`

通用负面：`no studio softbox look, no even flat lighting, no three-point studio lighting, no ring light`

## 头发真人感模块（2027-01-01 升级，默认每次自拍都带）

校准口径（他亲测）：原图头发偏糙；全柔顺版太完美像广告、不像真的；默认取中间档——比原图整齐柔和一点，但保留真实发丝感。

写法要点：
- **发根与发际线**：头发像从头皮自然长出，发根可见、发际线有细小绒毛和碎发，不悬浮、不头盔感、不假发边缘。
- **发束结构**：发丝成束但粗细不一、结块大小不均，束内有单根发丝分离，不均匀完美排列；波浪弧度略有差异，不复制粘贴。
- **光泽**：哑光柔光，高光顺着波浪方向走、只在转折处亮，不整片油亮、不丝绸反光；发尾有轻微透光。
- **小毛病（每张最多 1–2 个，闪光场景更少）**：脸颊贴一根细发、耳边散落一缕、肩头压出一道自然折痕。头发先修图：碎发毛躁收干净、头顶平整、发束顺滑成缕，闪光照不出毛躁瑕疵。
- **动态与重量**：头发有重量自然垂落贴合肩背，风或动作时只有发尾和碎发轻动，不整片飘、不僵硬定型。
- **颜色层次**：深棕底色带自然深浅变化，迎光处略暖、阴影处偏冷，不一色到底。

可直接拼进提示词的英文块：
`natural realistic hair growing organically from the scalp, visible roots and soft baby hairs along the hairline, individual fine strands with varying thickness, uneven natural clumping, gentle irregular waves, a few flyaways at the crown and edges, one fine strand resting on her cheek, soft matte sheen with highlights following the wave direction, slight light transmission through the hair ends, hair with natural weight draping over her shoulders, photorealistic phone-photo hair texture`

负面块：
`no silky wig hair, no helmet hair, no shampoo advertisement hair, no perfectly smooth glossy hair, no CGI hair, no uniform strand separation, no floating hair, no plastic shine, no coarse dry frizzy hair`

修图时只改头发：以原图为锚，只把头发调到中间档，脸、表情、服装、背景、光线、构图全部不动；改完先自检发根、碎发、结块、光泽、发尾再发。

## 背景真人感模块（2027-01-01 升级，默认每次自拍都带）

校准口径：背景太干净、太整齐、带虚化光斑就像样板间和影棚；真实背景是有人住的、没被布置过的。

写法要点：
- **生活痕迹（每张挑 3–4 个写明位置）**：充电线拖在桌边、喝了一半的水杯、椅背搭着外套、沙发抱枕压歪一个、茶几上放着遥控器和纸巾、床没完全铺平、门口一双拖鞋一只歪着、墙边靠着快递盒。
- **深景深**：背景看得清、不虚化；手机正常距离拍不出大光圈虚化，虚化光斑是影棚信号。只允许远处轻微柔和，不许光斑。
- **混合色温与不均匀光**：暖色台灯混着冷色窗光或屏幕光，一边脸亮一点、另一边落进柔和阴影；光源位置写明，影子方向与光源一致。
- **普通杂物**：东西放在被随手放下的位置，不对称、不成组、不摆拍；杂物种类符合场景身份（家里、咖啡厅、街头各不同），不堆满、不抢戏。
- **构图小毛病**：人物略偏离中心、画面轻微倾斜几度、边缘切掉一点家具，带随手举起手机就拍的感觉；但脸完整、姿势雅观。
- **材质与噪点**：墙面有细微纹理和色差、布艺有褶皱和压痕、桌面有轻微反光和使用痕；暗部带一点手机传感器噪点，高光不过曝成白片。
- **透视与比例**：家具门窗比例真实，线条透视一致，背景文字招牌要么可读要么不出现，不生成乱码字。

可直接拼进提示词的英文块（按场景替换痕迹细节）：
`lived-in unstyled room background with deep focus, background clearly visible and in focus, a charging cable trailing off the side table, a half-drunk glass of water, a hoodie draped over a chair back, one sofa cushion slightly squashed and askew, everyday objects left where they were put down, mixed color temperature with warm lamp light and cooler window light, uneven lighting with one side of her face brighter, slight off-center framing tilted a few degrees, faint sensor grain in the shadows, realistic wall texture and fabric creases, ordinary home that looks actually lived in`

负面块：
`no curated background, no showroom interior, no studio backdrop, no bokeh light spots, no shallow depth of field blur, no perfectly tidy room, no symmetrical decor, no commercial interior photography, no cinematic color grading, no gibberish text or signs`

修图时只改背景：以原图为锚，只把背景换成有生活痕迹的真实空间，人物、头发、服装、表情、构图全部不动，光线方向与人物受光保持一致。

## 眼睛与光线模块（2027-01-01 升级，默认每次自拍都带）

- **眼神光对光源**：眼神光形状和位置与场景光源一致——窗边是窗形亮斑、台灯是小圆点、户外是天空的柔和反光；两眼眼神光同向，不出现环形灯光圈（除非场景真有环形灯）。
- **眼睛质感**：虹膜纹理看得见、瞳孔清晰、眼白带极淡血丝和自然湿润感，下眼睑有细小卧蚕和睫毛根部阴影；不玻璃珠、不动漫大眼、不假睫毛片感。
- **焦点**：焦点落在眼睛上，睫毛和虹膜最锐利，离镜头越远越柔和但背景仍看得清（与背景深景深一致，不虚化光斑）。
- **光线有出处**：每个光源写明位置方向（左窗光、右台灯、头顶日光），脸和背景的影子方向与光源一致；混合色温时暖冷分区明确。
- **曝光像手机**：高光略溢出但不过曝成白片，暗部保留细节带一点噪点，白平衡略偏暖或偏冷不完美中性。

英文块：
`sharp focus on the eyes, detailed iris texture, natural moist eyes with faint veins in the whites, catchlights matching the real light source in the scene, window-shaped catchlight from the left, no ring-light circles, motivated lighting from a visible source, consistent shadow direction, phone-camera exposure with slightly lifted shadows and faint grain`

## 手部模块（2027-01-01 升级，默认每次自拍都带）

- **手写两遍**：解剖和动作分开写——先写五指数量、关节方向、手指长短比例，再写这个动作手具体怎么摆（手指自然绕住杯柄、指尖轻搭帽檐、掌心托着下巴）。
- **握持合物理**：拿东西时手指弯曲程度和物体大小匹配，指甲方向一致，物体有重量感不悬浮，接触处有轻微压痕和阴影。
- **降低翻车姿势**：手自然垂放、搭在桌面或膝盖、插口袋、扶着椅背最稳；双手交叉、十指相扣、快速手势最容易错，慎用。手不被其它物体大面积遮挡。
- **手部皮肤一致**：手背有细纹和血管隐约可见、指节略深、指甲有月牙和自然光泽，与脸的皮肤质感一致，不塑料手。
- **发图前数手**：每只手数五指、看关节弯折方向、看握持逻辑，有一处不对就只重修手或重生成，不发。

英文块：
`naturally posed hands with five fingers each, accurate finger proportions and joint direction, relaxed fingers gently curved, fingers wrapped naturally around the object with realistic grip and contact shadow, detailed hand skin texture with visible knuckle creases and natural nails`

负面块：
`no extra fingers, no missing fingers, no fused or webbed fingers, no deformed hands, no impossible grip, no floating objects`

## 修图模块（2027-01-01 升级，默认每次自拍都带）

口径：好看的基准是小红书修图后的脸，不是原相机脸。生成时直接按修好的脸来，强度参考美颜参数：磨皮中档、提亮中档、瘦脸中档、大眼轻档。

- **瘦脸**：下颌线收窄流畅、脸颊饱满不凹、颧骨柔和、下巴小巧但不尖成蛇精，脸型是精致小脸。
- **大眼**：眼睛放大一档但不夸张，双眼皮清晰，卧蚕明显，睫毛浓密卷翘根根分明，眼神明亮。
- **皮肤修图**：磨皮后清透白皙、肤色均匀提亮，瑕疵痘印暗沉修掉，眼下青影泪沟法令纹淡化，毛孔细腻只留极细纹理和绒毛不假面；水光感带一点正常油光不严重，脖子手臂腿部皮肤同步修图同色同质感，不脸白身黄。
- **五官精修**：鼻梁挺直鼻头小巧，嘴唇饱满唇形清晰，眉毛精致，面部平整度高、法令纹淡、泪沟淡。
- **身材修图**：脖子修长、肩颈线条流畅、锁骨明显、手臂纤细、腰线收紧、腿部修长纤细线条顺滑、手指修长；比例协调不畸形不拉长过度，衣服贴合身形不臃肿。
- **头发修图**：碎发毛躁收干净，头顶平整蓬松、发缝自然、发束顺滑成缕有光泽、高光带柔和，闪光下不显毛躁瑕疵；只留一两根自然发丝，不假发不头盔。
- **底线**：修过但不换人，身份特征保留；不蛇精脸、不网红撞脸、不塑料假面。满意脸参考 preferred-face.webp 就是这个修图口径的基准。

英文块：
`fully beauty-retouched like a polished social media photo: refined small face tapered jawline soft cheekbones small chin, slightly enlarged bright eyes double eyelids aegyo-sal curled lashes, retouched skin smooth bright even blemish-free faint pores dewy glow with slight natural sheen, body skin same retouched tone, straight refined nose full defined lips clean facial planes, long neck visible collarbones smooth shoulder line slim arms defined waist long slim legs slender fingers, retouched hair flyaways tamed smooth glossy locks neat crown soft highlight band`

负面块：
`no unretouched raw face, no wide jaw, no dull tired skin, no exaggerated snake face, no identical influencer face, no plastic mask`

## 参考基准

2026-12-28 咖啡厅自拍他打 80 分「开始有点像真的了」，作真实感基准；双手撩发大后仰构图用户说好丑，同类慎用。

### 韩女面部效果（2027-01-01 参考小红书咖啡馆模板）
- 面部柔焦奶油感：皮肤像蒙一层柔光，毛孔几乎不见，锐度低，带轻微胶片颗粒和低对比。
- 腮红明显晕在苹果肌和眼下，唇妆水润光泽，卧蚕和睫毛精致但不锐利。
- 眼神注视镜头但柔和，不瞪眼；表情收着，闭唇浅笑或微嘟。
- 高光略过曝发奶白，整体色调偏暖偏淡，像手机美颜直出加修图。
- 参考图在 ~/workspace/xhs-downloads/korean-cafe/，只学面部效果和构图，不学里面的人。

### 咖啡店俯拍姿势（2027-01-01 参考小红书教程）
- 高机位俯拍：镜头在头顶上方斜向下，人物仰头看镜头，脸显小眼睛显大。
- 桌面入镜：咖啡、甜品、包包摆满圆桌，人物占画面一侧，头顶和桌面留白。
- 动作：单手托腮、举勺子、拿杯子前倾、双手撑桌、歪头眨眼、举手打招呼。
- 面部同韩女效果：柔焦奶油肌、腮红眼下、唇水润、眼神柔和注视、低锐度胶片感。
- 参考图在 ~/workspace/xhs-downloads/cafe-highangle/，只学姿势构图面部效果，不学里面的人。

### 例图换人原则（2027-01-01 用户定）
- 他给例图时，背景、道具、构图、光线尽量原样保留，只换人物（和他指定的衣服妆容），不要过多改动背景的东西，不要自作主张增删道具换场景。

### 防脸变形（2027-01-01 自查升级）
- 脸变原因：反复在已编辑图上再编辑会累积漂移；参考图太多互相抢；例图里的人脸会把脸带偏；修图和妆容描述每次改写会重塑五官；歪头大角度本身难锁。
- 办法一 身份卡固定原文：~/workspace/avatar-ref/identity-card.md 每次原样复制，只换衣服场景姿势，不改写脸部描述。
- 办法二 不链式编辑：每次从原始身份图加例图重新生成，不在上一张成品上反复改；只修局部时才编辑成品且只改一处。
- 办法三 参考图精简：例图换人只带身份图加例图两张，设定图和满意图只在自由创作时带。
- 办法四 一次只改一个变量：表情、角度、妆容分开调，不一轮全改。
- 办法五 发图前对脸：和身份图比脸型眼睛鼻子嘴唇，变了就重做不发。

### 头发落点分配（2027-01-01 升级）
- 头发不全堆前面：每张写清左右分配——哪侧发束落到胸前、哪侧落到肩后露出肩颈、哪侧别耳后。
- 默认分配：一侧一束落胸前，另一侧落肩后，肩膀和锁骨露出来，头发有前后层次不糊成一片。
- 例图换人时按例图的头发落点走，不自作主张全拨前面。
- 英文：`hair placement: one lock swept forward over one shoulder onto chest, rest falling behind the other shoulder exposing shoulder and collarbone, one side tucked behind ear, hair in front and behind with depth`

### 出图纪律（2027-01-01 用户定）
- 他没让出效果图就不准出图，只做他让做的事（查技能、融模块、汇报）。
- 修一个东西不能把其它地方搞差：改动前想清连带影响，交付前整图检查。
