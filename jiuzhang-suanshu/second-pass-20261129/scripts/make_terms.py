"""Terminology register compiled against the complete reviewed reader."""
from pathlib import Path
import json,csv,re
R=Path(__file__).resolve().parents[1]
U=[json.loads(x)for x in (R/'edition/units.jsonl').read_text().splitlines()]
DATA=r'''
# Text structure and named methods
九章算術|Jiuzhang suanshu|The Nine Chapters on the Mathematical Art|Retain the edition’s full title; Nine Chapters is its contextual short form.
九章|Jiuzhang|Nine Chapters|Short title, not an independent work.
卷|juan|Juan|A textual division; distinguish the numbered subject chapter from its physical fascicle.
冊|ce|fascicle|Physical book count in the Song colophon, distinct from juan.
問|wen|Question|Introduces the requested quantity; ordinary interrogatives retain their natural syntax.
荅曰／答曰|da yue|Answer|Introduces the received answer, including erroneous numbers retained with notes.
術曰|shu yue|Method|Introduces the computational directions.
法曰|fa yue|Rule|Keep distinct from Method when the Chinese distinguishes them.
今有|jinyou|Suppose there is|The fixed problem opening and the named proportional rule; plural grammar may use are.
今有術|jinyou shu|“Suppose there is” method|The proportional procedure based on given number, given rate and sought rate.
重今有|chong jinyou|repeated “Suppose there is”|Successive proportional conversions through an intermediate commodity or rate.
九數|jiushu|nine branches of mathematics|The curriculum or classes of mathematical practice, not nine individual integers.
九九|jiujiu|nine-nines|Historical multiplication-table name, with a short explanatory gloss.
方田|fangtian|Rectangular Fields|The area-measurement chapter title; lower case in generic references.
粟米|sumi|Millet and Grain|The chapter distinguishes millet from processed grains, not merely from rice.
衰分|cuifen|Graded Distribution|Named proportional-allocation method and chapter.
少廣|shaoguang|Small Breadth|Literal chapter title; breadth is the varying divisor in area problems.
商功|shanggong|Assessing Works|Measurement of constructions, excavations and labour.
均輸|junshu|Equitable Transport|Transport and fiscal allocation, with equalized burdens as the commentary explains.
盈不足／嬴不足|yingbuzu|Excess and Deficit|Method and chapter; preserve the received graph variant in Chinese.
方程|fangcheng|rectangular arrays|Keep the historical arrangement term; do not insert modern equations into the running translation.
句股|gougu|base and altitude|The right-triangle method and chapter title; triangle may be supplied where the phrase names the figure.
重差|chongcha|double difference|Surveying method and work title; one singular title throughout.
正負術|zhengfu shu|positive and negative method|Rules for signed rod operations.
方程新術|fangcheng xin shu|new method for rectangular arrays|Liu Hui’s alternative elimination procedure, not a modern matrix algorithm inserted into the text.
新術|xinshu|new method|Keep the author’s relative designation; its priority is not independently asserted.
舊術|jiushu|old method|Keep distinct from jiushu 九數 despite identical untoned romanization.
異術|yishu|alternative method|A different procedure, not automatically a different result.
開方|kaifang|extract the square root|Operation rather than merely “open the square”; 開方除之 has the same procedural sense.
開平方|kai pingfang|extract the square root|Expanded form used in commentary.
開立方|kailifang|extract the cube root|Three-dimensional root operation.
開圓|kaiyuan|extract the circle|Find a diameter from a circle’s area under the stated circle rate.
開立圓|kailiyuan|extract the sphere|Find a diameter from a sphere’s volume under the stated sphere rate.
割圓術|geyuan shu|circle-cutting method|Successive polygonal subdivision; no modern limit notation inserted into the translation.
訂訛|ding'e|Corrections of Errors|Editorial supplement title; retain the apostrophe in romanization.
訂訛補圖|ding'e butu|Corrections of Errors and Supplementary Diagrams|Named editorial supplement, including its supplied-figure placeholders.
音義|yinyi|Sounds and Meanings|Phonetic and lexical explanation, not an additional arithmetic chapter.
# Arithmetic, fractions and proportional operations
實|shi|dividend; yield; area or volume; substance|Use dividend in division, yield for harvested grain, and geometrical content where stated; these are contextual senses of one word, not interchangeable operands.
法|fa|divisor; rule|Divisor in division and root extraction; rule or method in general discourse. A coefficient serving as a divisor keeps the historical functional name.
率|lü|rate|A relative numerical term; do not presume a modern dimensionless ratio in every context.
本率|benlü|original rate|The rate attached to the original quantities; basic rate is a transparent explanatory expansion.
通率|tonglü|common rate|Rates brought into a shared proportional system; not necessarily their sum.
定率|ding lü|fixed rate|A rate already settled for the construction.
密率|milü|precise rate|Li Chunfeng’s 22:7 circle rate in the relevant computations; “precise” does not claim exactness.
約率|yuelü|reduced rate|Rates after common reduction.
齊|qi|homogenize|Cross-scaling numerators or corresponding quantities while preserving the represented values.
同|tong|equalize|Bring denominators or corresponding measures to a common value; ordinary same/equal remains ordinary syntax.
通|tong|convert to common terms|Conversion or communication of rates; distinguish 通 from the homophonous 同.
齊同|qitong|homogenize and equalize|Keep the two operations distinct and in their stated order.
同齊|tong qi|equalize and homogenize|The reversed Chinese order is retained.
分|fen|fraction; part|Distinguish a fractional part from the named length subdivision fen.
分子／子|fenzi; zi|numerator|The counted parts of a fraction; not a literal child in calculations.
分母／母|fenmu; mu|denominator|The naming unit for the fractional parts.
約|yue|reduce|Reduction by a common factor or division by a specified quantity; the operand determines which.
約分|yuefen|reducing fractions|Greatest-common-factor procedure with repeated subtraction in this text.
等數|dengshu|equal number|The common divisor obtained by the stated reduction; do not silently replace the historical name by an algorithm name.
合分|hefen|combining fractions|Addition after numerator homogenization and denominator equalization.
減分|jianfen|subtracting fractions|Difference of commensurate fractions.
課分|kefen|comparing fractions|Determine the excess of one fraction over the other.
平分|pingfen|equalizing fractions|Redistribution to an equal value; distinguish from dividing a single quantity into equal shares.
經分|jingfen|dividing fractions|Division of fractional quantities as the chapter’s named procedure.
乘分|chengfen|multiplying fractions|Product of fractions.
通分|tongfen|convert into parts|Expand whole quantities under the denominator; a common-denominator operation where context requires.
通分内子|tongfen nazi|convert into parts and include the numerator|Mixed-number conversion; denominator times whole part plus numerator.
内子|na zi|include the numerator|Add the existing numerator after converting the whole part.
命分|mingfen|name the fraction|Express a remainder using the divisor or designated denominator.
命|ming|name|Assign a denominator, numerical value or multiplier according to the operation; not a new arithmetic operator.
少半|shaoban|one third (1/3); lesser half when the name itself is discussed|Traditional special fraction name. The literal name is retained where defined explicitly, so the explanation does not become the tautology 1/3 is 1/3.
太半|taiban|two thirds (2/3); large half when the name itself is discussed|Traditional special fraction name. Literal large half is retained with its numerical definition in the historical comparison of payments.
有奇|you qi|and a fraction|A remainder, not necessarily an odd number.
不盡|bu jin|not exhausted|A remainder remains; in roots this means no exact extraction at the stated stage.
不可開|bu ke kai|cannot be extracted exactly|A non-exact root, not a prohibition on approximation.
殘分|canfen|remaining fraction|Fractional remainder after the integral component.
微數|wei shu|minute number|Small residual subdivisions; no fixed modern infinitesimal is implied.
積分|jifen|accumulated fractions|Accumulation or compound fractions in the stated calculation; not modern calculus.
平實|pingshi|equalizing dividend|The auxiliary total used to equalize the entries.
列實|lieshi|entry dividend|Dividend or yield belonging to one entry; not the common equalizing total.
列數|lieshu|number of entries|Count of the separately set-out quantities.
衰|cui|proportional part|One weighting entry; verb forms are proportion or apportion proportionally.
列衰|liecui|arrayed proportions|The set of weighting entries, before allocation of the final total.
反衰／返衰|fancui|inverse proportions|Reciprocal weighting; both received forms are kept in Chinese.
重衰|chongcui|compound proportions|Successive or combined weighting factors.
差|cha|difference|Subtraction residue; in rank allocation it can mean grading or a graded difference.
差率|cha lü|difference rate|The constant difference of progression weights, or the difference of the stated rates.
凡差|fan cha|total difference|Difference over the entire specified span.
平率|ping lü|average rate|Mean over the stated group, rather than the rate of every individual member.
所有率|suoyou lü|given rate|The rate of what one has in the proportional rule.
所求率|suoqiu lü|sought rate|The rate corresponding to the sought quantity.
所有數|suoyou shu|given number|The actual given quantity to be scaled.
所求數|suoqiu shu|sought number|The actual sought quantity, distinct from its rate.
相與率|xiangyu lü|rates relative to one another|Mutually proportional entries.
相當之率|xiangdang zhi lü|corresponding rates|Rates of equivalence between two commodities or quantities.
副|fu|copy in an auxiliary position|Retain the original entry and work on a duplicate.
副置|fuzhi|set up a copy|A duplicate placement, not a replacement of the original number.
副并|fubing|sum in an auxiliary position|Sum the copied rates while keeping the separate entries.
并／併|bing|add together|Combine numerical quantities; identical sense across graph variants.
半|ban|halve|Divide by two, or one half as a noun.
倍|bei|double|Multiply by two; the factor is not merely an unspecified increase.
乘|cheng|multiply|Operand order follows the received words even when multiplication is commutative.
自乘|zi cheng|multiply by itself|Square the stated quantity.
再自乘|zai zi cheng|multiply by itself twice|Cube in the root-extraction context; not square twice to a fourth power.
互乘|hucheng|cross-multiply|Multiply paired crosswise quantities; mutual multiplication is the literal explanatory phrase in the postface.
維乘|weicheng|cross multiplication|Cross-products in false position or arrays; distinguish from ordinary adjacent multiplication.
徧乘／遍乘|biancheng|multiply throughout|Apply a single specified multiplier to every entry of the column.
轉相乘|zhuan xiang cheng|multiply in succession|Successive multiplication through the listed rates.
如法而一|ru fa er yi|divide by the divisor|The quotient operation expressed in the source idiom.
除|chu|divide; eliminate|Division when there is a divisor; removal/elimination when manipulating columns or geometrical pieces.
報除|baochu|divide in return|The corresponding denominator divides after multiplication; keeps the historical sequencing word.
連除|lianchu|divide jointly|Division through successive factors or units.
定除|ding chu|fixed division|Fixed divisor stage in the root procedure.
直除|zhichu|eliminate directly|Aligned subtraction in the array, not an independent long-division algorithm.
對減|duijian|subtract against one another|Paired subtraction of corresponding entries.
相減|xiang jian|subtract from one another|Keep the stated operand order; ambiguous or reversed received clauses are noted individually.
折除|zhechu|cancel by subtraction|Repeated or aligned elimination.
損益|sun yi|decrease and increase|Signed adjustments or reciprocal changes, as the context specifies.
消|xiao|cancel|Eliminate opposing contributions; ordinary geometrical 消 has its contextual sense.
相從|xiangcong|combine|Add like-named signed terms; not a spatial following in the arithmetic rule.
相消|xiangxiao|cancel one another|Combine unlike-named signed terms by their difference.
消息|xiaoxi|adjust|Increase or decrease a refinement term; no new external correction is supplied.
以少減多|yi shao jian duo|subtract the smaller from the larger|The two operands are explicit.
# Rod arrays, root extraction and false position
算|suan|counting rod; calculation|Physical rods in Liu Hui’s resource claims; operations in Dai’s 145/99 counts. The counting convention is recorded, not conflated.
䇿|ce|counting rod|A rod or rod count in the procedural discussion; distinct from 冊 fascicle.
位|wei|position|A place in the rod layout or positional numeral.
行|hang|column|Vertical assessment column in 方程; row is retained for horizontal root registers and field strips.
右行／左行／中行|you hang; zuo hang; zhong hang|right, left and middle column|Preserve spatial order of the received array.
頭位|touwei|head position|First commodity entry of a column.
次位|ciwei|next position|The following entry in the array.
下位|xiawei|bottom position|The lower entry; do not assume that every occurrence is the monetary total.
物位|wuwei|position of a thing|Commodity coefficient position.
下實|xiashi|lower dividend|The assessment total at the bottom of the array; yield is used when the total is grain.
減行|jianhang|subtraction column|Column resulting from or used in the stated subtraction, as its construction specifies.
重列|chonglie|set out anew|Rearrange or recopy resulting columns; missing renumbering is not invented.
正|zheng|positive|One of the two signed rod names, not necessarily a physical surplus.
負|fu|negative|The opposite signed rod name, not necessarily a physical deficit.
同名|tongming|same names|Same sign designation in the positive/negative rules.
異名|yiming|different names|Opposite sign designations.
無入|wuru|no entry|Can involve an empty place or a residual that has no entry in the retained column; Dai explicitly discusses both.
無對|wudui|no counterpart|No corresponding quantity against which to operate.
空位|kongwei|empty position|An empty rod place; not a missing unit of the edition.
相借|xiangjie|borrow from each other|Transfer between contrasted assessments; not necessarily a conserved simultaneous physical redistribution.
對易|duiyi|exchange crosswise|Interchange rates to obtain reciprocal commodity values.
程|cheng|assessment|An array’s quantified assessment; labour quota in construction problems is a separate contextual sense.
程數|cheng shu|assessment numbers|Entries of the compared assessments.
借一算|jie yi suan|borrow one counting rod|Set the unit auxiliary rod for root extraction.
步之|bu zhi|step it forward|Move the auxiliary rod to the stated place.
超一等／超二等|chao yi deng; chao er deng|skip one place; skip two places|Square-root and cube-root place shifts are different.
議|yi|estimate|Select the trial root digit or value; noun and verb use the same stem.
定法|ding fa|fixed divisor|Accumulated divisor in the root process.
方法|fang fa|square divisor|The face-area term in cube-root extraction.
亷法|lian fa|edge divisor|The linear edge term in cube-root extraction.
隅法|yu fa|corner divisor|The unit corner term in cube-root extraction.
隅方|yu fang|corner square|Square face assigned to the new corner cube.
從法|congfa|appended divisor|Additional linear coefficient used in the square-root operation.
折而下|zhe er xia|shift back and move down|Place-value shift during root extraction.
退位|tuiwei|shift the position back|Decimal-position adjustment; do not infer a change of physical unit without context.
一退法|yi tui fa|one-place retreat method|Named numerical approximation procedure in the circle computation.
定實|ding shi|fixed dividend|The settled radicand or dividend.
盈|ying|excess|Positive residual above the required amount in false position.
不足|buzu|deficit|Shortfall below the required amount.
朓|tiao|surplus|The metalinguistic definition names excess as surplus; retain the distinction from 盈.
朒|nü|shortfall|The metalinguistic definition names deficit as shortfall; retain ü and grammatical short/short by forms.
兩設|liang she|two suppositions|Two trial values in the false-position procedure.
假令|jialing|suppose|Introduces a trial or an explanatory example; distinguish from a stated answer.
設差|shecha|difference of suppositions|Difference between the trial values.
少設|shaoshe|reduced supposition|The difference of the trial payments, explicitly identified with 設差; not the smaller original trial payment.
定實|dingshi|fixed dividend|Same Chinese functional term; retain word spacing/romanization variants only as aliases.
正數|zhengshu|correct number|The value giving neither excess nor deficit; distinguish positive number where 正 is a sign.
不盈不朒|buying bunü|neither excess nor deficit|The zero-residual condition.
定行|dingxing|definite travel|Travel already completed at the fixed whole-day stage.
平行|pingxing|uniform travel|Motion at the fixed mean rate for the partial day.
益疾|yiji|daily increase in speed|The additive progression for the good horse.
減遲|jianchi|daily decrease in speed|The additive decrease for the inferior horse.
日分|rifen|fraction of a day|Partial-day solution, not a modern time conversion.
# Plane and solid geometry
廣|guang|breadth|Use consistently for the transverse dimension, including door breadth.
從|cong|length|Longitudinal dimension; verb 從 and signed addition are separate contextual senses.
袤|mao|length|The other longitudinal dimension word; sometimes the diagonal extent of a doorway in the received question.
長|chang|length|Ordinary length; distinct Chinese terms may legitimately share one English rendering.
高|gao|height|Vertical dimension, not automatically the right-triangle altitude.
深|shen|depth|Vertical depth of a pool, pit or vessel.
厚|hou|thickness|Third dimension of a board or an incremental solid layer.
正從|zhengcong|perpendicular length|Perpendicular distance for triangular or trapezoidal area, not the oblique side.
正廣|zhengguang|perpendicular breadth|Breadth perpendicular to the corresponding base/length.
周|zhou|circumference|Boundary length of a circle; circuit in a winding or general surrounding boundary.
圍|wei|girth|Circumference around a timber or object.
徑|jing|diameter; ring breadth in an annulus|The annular transverse distance is not the circle’s diameter; 周三徑一 still uses diameter.
半徑|banjing|radius|Half the diameter, including the inscribed-circle constructions.
中周|zhongzhou|inner circumference|Inner boundary of an annular field.
外周|waizhou|outer circumference|Outer boundary of an annular field.
弦|xian|hypotenuse; chord in a circle|Right-triangle slant or arc chord as the geometry requires.
句／勾|gou|base|The shorter leg in the defining convention; later diagrams may exchange orientations.
股|gu|altitude|The other leg of the right triangle, not necessarily a vertical height on the page.
矢|shi|arrow|Sagitta of an arc; arrows as objects in labour problems are distinct.
句深|gou shen|base depth|Received description of the sawing depth; preserve rather than silently replace its character.
弧|hu|arc|Curved boundary; an apparent 弧/弦 confusion is retained with a local note.
弧田|hutian|arc field|Circular segment or the semicircular special case under the stated method.
弧體|hu ti|body of the arc|The polygonal figure used to approximate the circular segment.
環田|huantian|annular field|Ring-shaped field; the incomplete ring case is distinguished in the commentary.
宛田|wantian|domed field|Received field category, evaluated by the stated lower circumference and diameter; do not merge with 弧田.
圭田|guitian|jade-tablet field|Triangular field named by the pointed jade tablet shape.
邪田|xietian|slanted field|Quadrilateral area case with the stated perpendicular measure.
箕田|jitian|dustpan field|Trapezoidal field with a tongue and heel.
舌|she|tongue|One parallel end of the basket-shaped field; distinguish 舌 used elsewhere as a surplus term.
踵|zhong|heel|The other parallel end of the basket-shaped field.
畔|pan|boundary|Field boundary; not a numerical remainder.
觚|gu|gon; polygon side|Polygonal count as in six-gon; preserve the figure’s specified number of sides.
六觚|liu gu|6-gon|Regular six-sided construction used in the circle argument; numeric style follows the other polygon orders.
十二觚|shi'er gu|12-gon|Successive polygonal approximation; numeric style follows the other polygon orders.
角|jiao|corner|Angle or vertex in a diagram; not automatically the hypotenuse.
面／靣|mian|side; face|Length of a square/cube side when extracting roots; plane face when describing a solid.
幂／羃／冪|mi|area|Plane content, generally a square or rectangular product.
積|ji|area; volume|Measured content: dimension follows the object, not the bare historical unit name.
方幂／方羃|fang mi|square area|Area of the square on the named side.
平羃|ping mi|plane area|Plane root-extraction content, contrasted with solid content.
立羃|li mi|solid area in root extraction; vertical-section area in mensuration|In the cube-root passage the literal solid area denotes volume; in mensuration it is a vertical cross-sectional area. Dimensions require the contextual distinction.
差羃|cha mi|difference area|Difference between successive polygon areas.
凡羃|fan mi|total area|Combined polygon or figure area.
修幂／脩幂|xiumi|oblong area|Area after rearranging coloured pieces into an elongated rectangle.
矩|ju|gnomon; set-square as a tool|Geometric gnomon may be opened into a rectangle with the stated breadth and length. The measuring tool remains a set-square. 表 is a different, upright gnomon.
矩幂|ju mi|gnomon area|Area of the surrounding or rearranged right-angled figure, not the physical tool.
矩句|ju gou|gnomon base|Compressed received construction term; corrupt instructions are not reconstructed from the word alone.
矩股|ju gu|gnomon altitude|Corresponding altitude-area construction.
亷／廉|lian|side-strip; edge in cube-root layout|Area-bearing strips in plane dissections, edge terms before thickness is supplied in cube extraction.
隅|yu|corner|The corner square or cube in a dissection; not a side-strip.
長方|changfang|oblong|Rectangular figure with unequal sides.
方|fang|square; rectangular arrangement in dissection|Do not force every 方 in a spatial rearrangement to mean a cube.
立方|lifang|cube|Three equal spatial dimensions.
立圓|liyuan|sphere|Three-dimensional round body; not a plane circle.
方錐|fangzhui|square pyramid|Pyramid with square base; no cone substitution.
圓錐|yuanzhui|circular cone|Circular-base pointed solid.
陽馬|yangma|yangma|Rectangular pyramid with one vertical edge in the construction; keep the historical solid name.
鼈臑／鱉臑|bienao|bienao|Right-angled tetrahedral component; literal “turtle’s forelimb” occurs only as etymology.
壍堵／塹堵|qiandu|qiandu|Right triangular prism in the volume dissections; not an ordinary trench wall in those computations.
方亭|fangting|square pavilion|Frustum with square parallel faces.
圓亭|yuanting|round pavilion|Frustum of a circular cone.
方堢壔|fang baodao|square fort-mound|Square prism; the compound includes the fort-wall term 堢.
圓堢壔|yuan baodao|round fort-mound|Cylindrical fort-mound, distinct from a circular frustum.
芻甍|chumeng|hay ridge|Triangular-prism/hipped-roof construction as its dimensions specify.
芻童|chutong|hay stack|The upper and lower rectangular faces are both supplied.
羨除|xianchu|tomb passage|Wedge-shaped excavation, with depth varying along its length.
盤池|panchi|basin pool|Pool whose mouth and bottom dimensions differ.
曲池|quchi|curved pool|Annular or curved excavation described by inner and outer arcs.
圓囷|yuanqun|round granary|Cylinder-shaped store with its stated top form.
方倉|fangcang|square granary|Storage solid; the capacity conversion is separate from geometric volume.
體勢|tishi|bodies and their configurations|Relative arrangement or dimensional dependence, not a new measured magnitude.
牟合方蓋|mouhe fanggai|matched square umbrella|Liu Hui’s intersecting-cylinder construction; distinguish its volume from the enclosed sphere.
合蓋|hegai|combined umbrella|Short designation for the same intersecting-cylinder construction.
圓率|yuanlü|circle rate|The stated rate assigned to the round cross-section, not automatically modern pi.
方率|fanglü|square rate|Corresponding rate assigned to the square cross-section.
出入相補|churu xiangbu|what goes out and in makes up for each other|Area-preserving cutting and rearrangement; missing diagrams are not recreated as source evidence.
朱|zhu|vermilion|Diagram colour; 赤 rods and blocks remain red.
靑／青|qing|blue-green|Diagram colour and thread. Commodity 青絲 is blue silk; 青禾 is green grain, both established contextual names.
黃|huang|yellow|Diagram colour; not a universal numerical coefficient.
白|bai|white|Uncoloured or white diagram area, or named crop category where stated.
赤|chi|red|Positive counting rods and red solid blocks, distinguished from vermilion 朱.
黑|hei|black|Negative rods, black blocks or named crop category as stated.
表|biao|gnomon; surveying pole|Upright marker for shadow or sight-line measurement; distinct from the geometric gnomon 矩.
重表|chongbiao|double gnomons|Paired upright markers for indirect measurement.
累矩|leiju|stacked set-squares|Surveying instruments, not stacked geometrical gnomon areas.
規|gui|compass|Circle-drawing instrument or its traced circle in the received diagram language.
三望／四望|sanwang; siwang|three sightings; four sightings|Named surveying arrangements in Liu Hui’s preface.
景|jing|shadow|The received graph used for a gnomon’s shadow.
見句／見股|jian gou; jian gu|given base; given altitude|A measured or already available leg, distinct from its proportional rate.
句弦差|gou xian cha|difference of base and hypotenuse|Positive excess of hypotenuse over base unless the source explicitly reverses a subtraction.
股弦差|gu xian cha|difference of altitude and hypotenuse|Positive excess of hypotenuse over altitude.
句股差|gou gu cha|difference of base and altitude|Leg difference in the stated construction.
句股并|gou gu bing|sum of base and altitude|Length sum, not an area unless the source incorrectly names it so and a note records that.
容方|rongfang|contained square|Square inscribed in the right triangle.
容圓|rongyuan|contained circle|Incircle of the right triangle.
鐻道／鋸道|ju dao|saw path|Chord of the circular timber, distinct from saw depth.
鐻深|ju shen|saw depth|Sagitta of the chord cut.
閫|kun|threshold|Reference line for the two-leaf door problem.
# Measures, commodities and work assessment
步|bu|bu|Length unit; bare bu in a field area denotes square bu according to the source’s convention.
畝|mu|mu|Area unit, 240 square bu in the procedures checked here.
頃|qing|qing|Area unit, 100 mu.
里|li|li|Distance unit, 300 bu in the stated surveying and transport calculations; distinguish 釐.
丈|zhang|zhang|10 chi in the calculations.
尺|chi|chi|10 cun; a bu is 6 chi in the field conversions.
寸|cun|cun|10 fen as length; bare cun also labels square/cubic content in historical metrological descriptions.
分|fen|fen|One tenth of a cun in the linear decimal scale; distinguish a generic fractional part.
釐|li|li|One tenth of a fen; not the distance unit 里.
毫|hao|hao|One tenth of a li 釐 in the linear decimal scale.
秒|miao|miao|One tenth of a hao in the circle calculation’s length scale.
忽|hu|hu|One tenth of a miao there; not the capacity unit 斛.
斛|hu|hu|Capacity unit, 10 dou.
斗|dou|dou|Capacity unit, 10 sheng; distinguish ancient Qi 豆.
升|sheng|sheng|Capacity unit, 10 ge in the vessel computations.
合|ge|ge|Capacity subdivision, 2 yue in the stated vessel arithmetic.
龠|yue|yue|Half a ge in that arithmetic.
勺|shao|shao|Named capacity subdivision in the historical inscription discussion; no unneeded modern equivalent supplied.
豆|dou|dou (豆)|Ancient Qi measure of 4 sheng; homophonous with 斗 but not the same capacity.
區|ou|ou|Ancient Qi measure, 4 dou 豆.
釜／鬴|fu|fu|Ancient measure, 4 ou or 64 sheng in the cited account; the corrupted later 42-sheng claim remains noted.
鍾|zhong|zhong|Ancient Qi measure, 10 fu or 640 sheng.
石|dan|dan|Weight unit in load and grain-bundle problems; 120 jin in the stated weight scale.
鈞|jun|jun|30 jin in the weight conversions.
斤|jin|jin|16 liang.
兩|liang|liang|24 zhu.
銖|zhu|zhu|Small weight unit; distinguish vermilion 朱.
錢|qian|qian|Numbered cash unit; cash is retained when naming money generally rather than a numerical unit.
匹|pi|pi|Bolt of cloth, 4 zhang in the stated textile problems; classifier for horses is translated naturally.
翭|hou|hou|Count unit for feathers; not a length conversion.
枚|mei|piece|Counted object, including coins, gold/silver pieces and tiles.
秉|bing|bundle|Counted bundle of stalks, not a universal fixed mass.
更|geng|watch|Time division where stated; no modern clock-hour conversion imposed.
日|ri|day|Calendar or work/travel day; 日/曰 confusions are left in Chinese and noted.
粟|su|millet|Unprocessed reference commodity in the conversion schedule.
米|mi|grain; hulled grain when contrasting 粟|Generic processed grain; do not force the species rice unless 稻 is stated.
糲米|limi|coarse grain|Rate 30 against millet 50 in the received schedule.
粺米|baimi|fine grain|Rate 27; distinct from polished 糳 and imperial 御.
糳米|zuomi|polished grain|Rate 24; avoid refined as a competing grade name.
御米|yumi|imperial grain|Rate 21.
糲飯|lifan|cooked coarse grain|Rate 75.
粺飯|baifan|cooked fine grain|Rate 54.
糳飯|zuofan|cooked polished grain|Rate 48.
御飯|yufan|cooked imperial grain|Rate 42.
小䵂|xiaozhi|fine wheat meal|Li Ji’s Sounds and Meanings explains the fine wheat component; rate 13 1/2.
大䵂|dazhi|coarse wheat meal|Coarser wheat product; rate 54.
菽|shu|soybeans|Distinguish 荅; botanical specificity follows the lexical gloss and conventional commodity sense.
荅／答|da|small beans|Retain the commodity category without silently identifying a modern species; 答 as Answer is a different context.
麻|ma|hemp seed|Grain-volume commodity, not textile hemp fibre in these assessments.
麥|mai|wheat|The grain commodity of rate 45.
稻|dao|paddy rice|Unhulled rice, rate 60.
䜴|chi|fermented beans|Processed bean commodity, rate 63.
飱|sun|soaked cooked grain|Prepared food category, rate 90.
熟菽|shushu|cooked soybeans|Rate 103 1/2; shushu here is not a book title.
糵|nie|malt|Germinated grain product, rate 175.
𮮐／黍|shu|broomcorn millet|Distinguish from 粟 in the five-commodity array.
惡粟|esu|inferior millet|Quality qualifier in the multistage conversion problem.
故米|gumi|original hulled grain|故 specifies the grain already in the vessel, not the commodity word 穀.
縑|jian|double-thread silk|Li Ji’s lexical account distinguishes the paired-thread fabric.
素|su|plain silk|Undyed/plain fabric, not millet despite identical romanization.
絡絲|luosi|raw silk|The first material stage in the stated mass conversions.
練絲|liansi|refined silk|Processed silk stage; refined is reserved here, not used for a grain grade.
靑絲／青絲|qingsi|blue silk|Established commodity name; not harmonized to a diagram colour.
縑練|jianlian|refined double-thread silk|Fabric plus processing description where combined.
瓴甓|lingpi|bricks|Paired compound denotes bricks, not two distinct products.
矯矢|jiao shi|straighten arrows|One separate labour operation.
羽矢|yu shi|fletch arrows|Attach feathers, not make the shaft.
筈矢|kuo shi|nock arrows|Prepare the nock, not straighten or fletch.
牡瓦|mu wa|male tiles|One of the two tile types in the work-rate problem.
牝瓦|pin wa|female tiles|The other tile type; their times must be combined for complete output.
武馬|wu ma|war horse|Li Ji explicitly glosses 戎馬; strength explains the type but does not replace the military sense.
中馬|zhong ma|middle-grade horse|Intermediate pulling capacity.
下馬|xia ma|low-grade horse|Lower pulling capacity, distinct from the verb dismount.
璡|jin|jade-like stone|Lexical gloss: fine stone next to jade; not necessarily true jade.
葛|ge|kudzu vine; vine thereafter|Wound plant whose length is found from the unrolled helical configuration; the shorter repeated form refers to the same plant.
醇酒|chunjiu|pure wine|Undiluted component in the mixture problem.
行酒|xingjiu|ordinary wine|The mixed/diluted wine being distributed.
堅|jian|compacted earth|Earth-volume state, distinct from rammed 築 and loose 壤.
築|zhu|rammed earth|Earth after ramming in the conversion ratios.
壤|rang|loose earth|Loosened excavated volume.
穿|chuan|excavated ground|Earth in the excavation/undisturbed-ground reference state of the ratios.
墟|xu|pit|Empty excavation, not another density of earth.
程|cheng|standard|Work, travel or capacity standard; assessment is its distinct array-context sense.
功|gong|work|Labour or completed quantity according to the procedure.
定功|dinggong|fixed work|Standard output used as the divisor for workers.
出土功|chutu gong|earth-removal work|Output in moving excavated material.
人功|rengong|person’s work|One person’s daily or specified output.
工食|gongshi|workers’ food|Subsistence supplied during the work, where specified.
算|suan|tax unit|Fiscal assessment count in the transport chapter, distinct from rods or arithmetic operations.
戸／戶|hu|household|Fiscal or allocation unit, not the capacity hu 斛.
經賦|jingfu|regular levy|The levy under the stated statutory or standard rates; textual ambiguity is noted locally.
均賦|junfu|equitable levy|Allocation proportionate to the agreed burdens.
道里|daoli|road distance|Travelled route, not necessarily straight-line separation.
車行|chexing|cart travel|Loaded/empty rates are kept distinct.
行程|xingcheng|travel quota|Distance traversed in the stated time.
科率|kelü|graded rate|Rate used to assign the levy or work.
# Persons, offices, ranks and works
劉徽|Liu Hui|Liu Hui|Named Wei commentator; 263 is the traditional commentary date given in the task.
李淳風|Li Chunfeng|Li Chunfeng|Named leader of the Tang annotators; et al. retains 等.
戴震|Dai Zhen|Dai Zhen|Named supplement editor; 東原 is his style, not a second author.
載震|Zai Zhen|Zai Zhen [received variant]|The received supplement heading’s graph is preserved and identified as a variant of Dai’s name.
東原|Dongyuan|Dongyuan|Dai Zhen’s style in the headings.
孔繼涵|Kong Jihan|Kong Jihan|The signature attributes the closing postface.
趙君卿|Zhao Junqing|Zhao Junqing|Name/style as quoted; do not replace it with an externally expanded personal name.
祖冲之|Zu Chongzhi|Zu Chongzhi|Named historical mathematician in the postface.
祖暅之|Zu Gengzhi|Zu Gengzhi|Name as given in the sphere discussion; no silent shortening.
張蒼|Zhang Cang|Zhang Cang|Han figure named in the preface.
耿壽昌|Geng Shouchang|Geng Shouchang|Han official named in the preface.
王莽|Wang Mang|Wang Mang|Named maker/commissioner in the vessel inscriptions.
王孝通|Wang Xiaotong|Wang Xiaotong|Named author criticized by the postface; the criticism remains Kong’s judgement.
馬氏融|Ma Rong|Ma Rong|Quoted commentator in the postface.
鄭君|Zheng|Lord Zheng|Retain the source’s honorific designation without inserting an unstated full name.
錢曉徵|Qian Xiaozheng|Qian Xiaozheng|Scholar named by style in the postface.
莫濰|Mo Wei|Mo Wei|Collator named at the end of Juan 9.
包犧|Baoxi|Baoxi|Received mythic name; not silently normalized to another familiar form.
隸首|Lishou|Lishou|Name in the attributed account of the origin of number.
黃帝|Huangdi|Yellow Emperor|Established title/name, with the edition’s romanization.
周公|Zhou gong|Duke of Zhou|Established historical title.
大司農|Da sinong|Grand Minister of Agriculture|Title in Han/Jin discussions; no identification with a modern ministry.
大司農中丞|da sinong zhongcheng|Assistant to the Grand Minister of Agriculture|Full office held by Geng Shouchang in the preface.
大司徒|da situ|Grand Minister of Education|Ritual-office title in the quoted Zhou text.
保氏|Baoshi|Guardian|Office responsible for the curriculum in the quoted Zhou account.
太史令|taishi ling|Grand Astrologer|Li Chunfeng’s substantive office in the headings.
朝議大夫|chaoyi dafu|Grand Master for Court Discussion|Civil rank, kept distinct from the substantive office.
上輕車都尉|shang qingche duwei|Senior Commandant of Light Chariots|Honorary military rank; 上 is Senior here, not Supreme.
行|xing|serving as|Rank-status modifier in office titles, not the array noun hang. Song rank relation is explained in the colophon note.
守|shou|holding the office of|Rank-status modifier; does not by itself assert an acting appointment.
試|shi|appointed with shi status as|Retains the technical Song rank relation without implying probation.
秘書省／祕書省|Mishu sheng|Palace Library|Institution in the publication colophon.
校書郎／校書郞|jiaoshu lang|Editor in the Palace Library|Substantive collation office.
秘書丞／祕書丞|mishu cheng|Assistant Director of the Palace Library|Distinct from the corrupted-looking 郞丞 wording preserved separately.
秘書郞丞|mishu lang cheng|Assistant (lang cheng) of the Palace Library|Unusual received office form retained and explicitly noted.
秘書少監／祕書少監|mishu shaojian|Vice Director of the Palace Library|Substantive library office.
宣德郎|Xuande lang|Gentleman for Promoting Virtue|Rank name; 降授 is demotion, not part of the title.
承議郎|Chengyi lang|Gentleman for Comprehensive Counsel|Keep distinct from 奉議 and 朝議.
朝奉郎|Chaofeng lang|Gentleman for Court Service|Civil rank.
奉議郎|Fengyi lang|Gentleman for Rendering Counsel|Civil rank distinct from 承議.
朝請郎|Chaoqing lang|Gentleman for Court Audiences|Civil rank.
朝散郎|Chaosan lang|Gentleman for Court Attendance|Distinct from the discussion/counsel ranks.
中大夫|Zhong dafu|Grand Master of the Palace|Rank in the Song colophon.
通議大夫|Tongyi dafu|Grand Master for Thorough Counsel|Civil rank.
正議大夫|Zhengyi dafu|Grand Master for Upright Counsel|Civil rank.
金紫光祿大夫|Jinzi guanglu dafu|Grand Master of Glorious Emolument with Gold and Purple|Keep 光祿 and the gold/purple distinction visible in the title.
尙書右丞|shangshu youcheng|Right Assistant Director of the Department of State Affairs|Side and administrative level are both retained.
尙書左丞|shangshu zuocheng|Left Assistant Director of the Department of State Affairs|Distinct from the right assistant director.
尙書右僕射|shangshu youpushe|Right Vice Director of the Department of State Affairs|Distinct from assistant director 丞.
尙書左僕射|shangshu zuopushe|Left Vice Director of the Department of State Affairs|Distinct side of the same senior office.
中書侍郎／中書侍郞|zhongshu shilang|Vice Director of the Secretariat|Separate institution from the Chancellery.
門下侍郎|menxia shilang|Vice Director of the Chancellery|Separate institution from the Secretariat.
上騎都尉|shang qiduwei|Senior Commandant of Cavalry|Honorary rank.
上䕶軍|shang hujun|Senior Protector-General|Keep senior rank distinct from 䕶軍.
䕶軍|hujun|Protector-General|Honorary rank without the senior modifier.
上柱國|shang zhuguo|Supreme Pillar of State|Keep the edition’s established rendering of this distinct rank.
開國侯|kaiguo hou|Dynasty-Founding Marquis|Title with named commandery; not an assertion about founding the dynasty personally.
開國公|kaiguo gong|Dynasty-Founding Duke|Noble grade distinct from marquis.
食邑|shiyi|fief|Nominal households assigned to the title.
食實封|shi shifeng|actual fief|Revenue-bearing household count, separately preserved from nominal fief.
賜緋魚袋|ci fei yudai|granted crimson robes and a fish pouch|Colour belongs to robes; the wording does not describe a crimson pouch.
賜紫金魚袋|ci zi jin yudai|granted purple robes and a gold fish pouch|Separates robe colour from pouch material.
臣|chen|your servant|Memorial formula, including the separately bracketed small-print occurrences.
大夫|dafu|dafu|Ancient graded rank in the distribution chapter; do not conflate with later compound Grand Master titles.
不更|bugeng|bugeng|Rank numbered 4 in the example.
簪褭|zanniao|zanniao|Rank numbered 3 in the example.
上造|shangzao|shangzao|Rank numbered 2 in the example.
公士|gongshi|gongshi|Rank numbered 1 in the example.
馮翊|Pingyi|Pingyi|DILA place authority gives píng yì; not Fengyi.
周官|Zhou guan|Offices of Zhou|Work title; romanized short title retained in later citations.
考工記|Kaogong ji|Kaogong ji|Named craft treatise quoted within the Zhou text.
周髀算經|Zhoubi suanjing|Zhoubi suanjing|Work quoted through Zhao Junqing; no external text supplied into the reader.
漢書|Han shu|Han shu|Dynastic history cited for metrology.
律歷志|Lüli zhi|Treatise on Pitch-pipes and the Calendar|Named treatise within the history.
左氏傳|Zuo shi zhuan|Zuo shi zhuan|Quoted historical work on the old Qi measures.
墨子|Mozi|Mozi|Work cited for rank grades.
號令|Haoling|Orders and Commands|Chapter of Mozi.
大雅|Daya|Greater Odes|Named poetic division cited for grain terminology.
算經十書|Suanjing shishu|Ten Mathematical Classics|Series note; anonymous editorial series designation, not Liu’s commentary.
九章重差|Jiuzhang chongcha|Double Difference of the Nine Chapters|Work designation in Kong’s postface.
海島算|Haidao suan|Sea Island Computations|The surveying work as named in the received postface.
綴術|zhuishu|art of connecting|Keep the postface’s wording; the named historical work and verb sense are not silently expanded.
旁要|pangyao|Pangyao|Historical curriculum name explained by Kong; an uncertain etymology is not converted into a modern subject title.
夕桀|xijie|Xijie|Received corrupt title, with Kong’s proposal retained as his proposal.
六經|liujing|Six Classics|Collective work designation.
六藝|liuyi|six arts|Curricular arts, distinct from the Six Classics when the text speaks of training.
八卦|bagua|eight trigrams|Cosmological/curricular term in the preface, not a mathematical proof claim.
六爻|liu yao|six lines|Lines of the hexagram in the preface.
兩儀|liangyi|two modes|Cosmological term in the attributed origin account.
四象|sixiang|four images|Cosmological term in the preface.
律呂|lülü|pitch-pipes|Pitch standards associated with the calendar and metrology.
律嘉量|lü jialiang|standard excellent-measure|Inscribed name of Wang Mang’s measure; not a conversion to a modern standard.
庣旁|tiaopang|side margin|Radial excess over the half-diagonal of the inner square; a contrary received numerical sign is noted locally.
'''
DATA += '\n'+(R/'scripts/terms_supplement.txt').read_text()
records=[];cat='';absent=[]
for line in DATA.strip().splitlines():
 if not line.strip():continue
 if line.startswith('# '):cat=line[2:];continue
 zh,roman,en,reason=line.split('|');forms=zh.split('／')
 ids=[u['id']for u in U if any(f in u['zh']for f in forms)]
 if not ids:absent.append(zh);continue
 records.append(dict(category=cat,zh=zh,romanization=roman,rendering=en,reason=reason,units='; '.join(ids)))
with(R/'TERMS_DATA.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=['category','zh','romanization','rendering','reason','units'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(records)
lines=['# Technical terminology: 九章算術','',f'This register contains {len(records)} contextual entries, compiled after the complete 689-unit comparison. Chinese forms and source revisions are unchanged. References below identify occurrences in the supplied text, not external replacement readings. The machine-readable companion `TERMS_DATA.tsv` gives all matched unit IDs.','', 'A single English choice is used for a technical sense. The same graph can have several explicitly distinguished senses: 實 can be a dividend, grain yield or geometrical content; 法 can be a divisor or a rule; 行 is a column in rectangular arrays, a row in a horizontal root register, and xing in an office title. Such distinctions are not forced into one misleading English word. Capitalization, inflection, transparent expansions such as “rate of what one has” for given rate, and spacing within the edition’s untoned romanization do not change the chosen term.','', 'Numbers and units retain the historical system. Area and volume are not silently converted to modern SI units. Bare 尺 or 寸 in a dimensional computation may denote square/cubic content; mixed decimal subunits in such passages describe fractional content at the stated dimensional level, not cubes of every successively smaller linear unit. Local discrepancies are identified in translator’s notes.','', 'The glossary does not certify the received historical attributions or restore missing diagrams. Circle rates are the rates stated by the respective authors. The 22:7 “precise rate” remains an approximation. Geometric 矩 is rendered gnomon, including a rearranged rectangular form; measuring 矩 is a set-square, and an upright 表 is a gnomon or surveying pole.','', 'Lexical and title checks consulted Li Ji’s *Sounds and Meanings*, the *Song shi* office/rank treatises, the DILA place authority and the *Kangxi zidian*; complete APA-style references, addresses, revisions and retrieved-content hashes appear in `edition/SOURCES.md`. Crosswork comparisons are in `TERMS_CROSSWORK.tsv`; no text of those other works is republished here.','']
last=None
for r in records:
 if r['category']!=last:
  lines += ['## '+r['category'],'','| Chinese | Romanization | Chosen rendering | Reason and source units |','|---|---|---|---|'];last=r['category']
 ids=r['units'].split('; ');short='; '.join(ids[:3])+(' and further occurrences'if len(ids)>3 else'')
 lines.append('| '+ ' | '.join([r['zh'],r['romanization'],r['rendering'],r['reason']+' Source: '+short+'.'])+' |')
lines += ['', '## Metrological relations used in the recomputations','', '| System | Relations attested or used by these procedures |','|---|---|','| Length | 1 zhang = 10 chi; 1 chi = 10 cun; 1 cun = 10 fen; successive 釐, 毫, 秒, 忽 are decimal subdivisions in the circle calculations; 1 bu = 6 chi; 1 li 里 = 300 bu. |','| Field area | 1 mu = 240 square bu; 1 qing = 100 mu. |','| Capacity | 1 hu = 10 dou; 1 dou = 10 sheng; 1 sheng = 10 ge; 1 ge = 2 yue in the vessel computation. |','| Ancient Qi capacity | 1 dou 豆 = 4 sheng; 1 ou = 4 dou 豆; 1 fu = 4 ou = 64 sheng; 1 zhong = 10 fu. These are distinguished from contemporary 斗/斛. |','| Weight | 1 dan = 4 jun = 120 jin; 1 jun = 30 jin; 1 jin = 16 liang; 1 liang = 24 zhu. |','| Cloth | 1 pi = 4 zhang in the textile problems. |','', 'These relations are arithmetic conventions of the supplied passages. They are not claims that all historical realizations of a unit had one physical size. The Song dates remain reign-year/lunar-month dates; no unsupported Gregorian conversion has been inserted.','']
(R/'TERMS.md').write_text('\n'.join(lines))
print('Glossary entries',len(records));print('Terms not present and therefore excluded:',absent)
