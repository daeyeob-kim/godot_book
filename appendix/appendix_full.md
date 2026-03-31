# 부록 A. GDScript 치트시트

## 기본 문법

```gdscript
# 변수
var x: int = 10
var name: String = "hello"
const MAX: int = 100
@export var speed: float = 5.0
@onready var label: Label = $Label

# 함수
func greet(name: String, prefix: String = "Mr.") -> String:
    return "Hello %s %s" % [prefix, name]

# 조건
if x > 0:
    pass
elif x == 0:
    pass
else:
    pass

# match (switch)
match value:
    1: print("one")
    2, 3: print("two or three")
    _: print("other")

# 반복
for i in range(10): pass
for item in array: pass
while condition: pass
for key in dictionary: pass

# 문자열
"Hello %s" % name
"%d items, ₩%d" % [count, price]
```

## 클래스와 씬

```gdscript
class_name MyClass
extends Node2D

signal my_signal(value: int)

func _ready() -> void: pass
func _process(delta: float) -> void: pass
func _input(event: InputEvent) -> void: pass
func _gui_input(event: InputEvent) -> void: pass

# 시그널
my_signal.emit(42)
other.my_signal.connect(_handler)

# 노드 참조
$ChildNode                      # 직접 자식
get_node("Path/To/Node")        # 경로로
get_parent()                     # 부모
get_children()                   # 자식 배열
get_tree().get_nodes_in_group("enemies")  # 그룹
```

## 컬렉션

```gdscript
# Array
var arr: Array[int] = [1, 2, 3]
arr.append(4)
arr.filter(func(x): return x > 2)    # [3, 4]
arr.map(func(x): return x * 2)       # [2, 4, 6, 8]
arr.any(func(x): return x > 3)       # true
arr.all(func(x): return x > 0)       # true

# Dictionary
var dict: Dictionary = {"a": 1, "b": 2}
dict["c"] = 3
dict.has("a")          # true
dict.get("z", 0)       # 0 (기본값)
dict.keys()            # ["a", "b", "c"]
dict.values()          # [1, 2, 3]
```

## Tween

```gdscript
var tween = create_tween()
tween.tween_property(node, "position", Vector2(100, 200), 0.5)
tween.tween_callback(func(): print("done"))
tween.tween_interval(1.0)
tween.set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
tween.set_parallel(true)
await tween.finished
```

## 타이머

```gdscript
await get_tree().create_timer(2.0).timeout    # setTimeout
# Timer 노드: setInterval
```

## 씬과 리소스

```gdscript
const Scene = preload("res://scene.tscn")
var instance = Scene.instantiate()
add_child(instance)
instance.queue_free()
get_tree().change_scene_to_file("res://scene.tscn")
```

## 파일

```gdscript
# 쓰기
var f = FileAccess.open("user://save.json", FileAccess.WRITE)
f.store_string(JSON.stringify(data))

# 읽기
var f = FileAccess.open("user://save.json", FileAccess.READ)
var json = JSON.new()
json.parse(f.get_as_text())
var data = json.data
```

---

# 부록 B. 웹 개발 ↔ Godot 완전 매핑표

| 웹 | Godot | 비고 |
|----|-------|------|
| DOM Tree | Scene Tree | 노드 트리 |
| `<div>` | Control | 기본 UI 요소 |
| Component | Scene (.tscn) | 재사용 단위 |
| CSS | Theme | 스타일링 |
| Flexbox | VBox/HBoxContainer | 레이아웃 |
| Grid | GridContainer | 그리드 |
| `padding` | MarginContainer | 여백 |
| `overflow:scroll` | ScrollContainer | 스크롤 |
| `z-index` | z_index / CanvasLayer | 겹침 순서 |
| `position:fixed` | CanvasLayer | 고정 레이어 |
| Event Listener | Signal | 이벤트 |
| `stopPropagation` | `accept_event()` | 전파 중단 |
| `pointer-events:none` | `mouse_filter=IGNORE` | 입력 무시 |
| CSS `transition` | Tween | 보간 애니메이션 |
| CSS `@keyframes` | AnimationPlayer | 키프레임 |
| `requestAnimationFrame` | `_process(delta)` | 프레임 루프 |
| `DOMContentLoaded` | `_ready()` | 초기화 |
| `setTimeout` | `create_timer().timeout` | 지연 |
| `setInterval` | Timer 노드 | 반복 |
| `import` | `preload()` | 정적 로드 |
| `dynamic import()` | `load()` | 동적 로드 |
| Router | `change_scene_to_file()` | 화면 전환 |
| Redux/Vuex | Autoload | 전역 상태 |
| `localStorage` | FileAccess (user://) | 로컬 저장 |
| ActiveRecord Model | Resource | 데이터 클래스 |
| `.env` / config | ConfigFile | 설정 |
| `<img>` | TextureRect / Sprite2D | 이미지 |
| `<button>` | Button | 버튼 |
| `<input>` | LineEdit | 텍스트 입력 |
| `<select>` | OptionButton | 드롭다운 |
| `cursor: pointer` | `mouse_default_cursor_shape` | 커서 |
| `opacity` | `modulate.a` | 투명도 |
| `object-fit` | `stretch_mode` | 이미지 크기 |
| npm / RubyGems | Asset Library | 패키지 |
| `package.json` | `project.godot` | 프로젝트 설정 |
| RSpec / Jest | GUT | 테스트 |
| GitHub Actions | GitHub Actions | CI/CD |
| `I18n.t()` | `tr()` | 번역 |
| `console.log` | `print()` | 디버깅 |

---

# 부록 C. 유용한 Godot 플러그인

| 플러그인 | 용도 |
|---------|------|
| **Dialogic 2** | 비주얼 대화 시스템 (비주얼 노벨 스타일) |
| **GUT** | 유닛 테스트 프레임워크 |
| **Phantom Camera** | 고급 카메라 시스템 |
| **Godot Steam** | Steam API 통합 |
| **Limbo AI** | 행동 트리 / FSM |
| **GDScript Toolkit** | 린터 + 포매터 (`pip install gdtoolkit`) |

---

# 부록 D. 참고 리소스

**유사 게임:** Papers Please, Not Tonight, The Westport Independent, Orwell
**학습:** [docs.godotengine.org](https://docs.godotengine.org), [GDQuest](https://youtube.com/@gdquest), [Brackeys](https://youtube.com/@Brackeys)
**에셋:** [Kenney.nl](https://kenney.nl), [OpenGameArt](https://opengameart.org), [Freesound](https://freesound.org)

---

# 부록 E. 프로젝트 완성 코드 구조

```
immigration_game/
├── project.godot
├── scenes/
│   ├── title/title_screen.tscn
│   ├── game/
│   │   ├── briefing.tscn
│   │   ├── game_day.tscn
│   │   └── end_of_day.tscn
│   ├── documents/
│   │   ├── passport_view.tscn
│   │   ├── entry_permit_view.tscn
│   │   └── document_field.tscn
│   ├── ui/
│   │   ├── dialog_box.tscn
│   │   ├── hud.tscn
│   │   └── settings_menu.tscn
│   └── endings/ (5종)
├── scripts/
│   ├── data/ (PassportData, EntryPermitData, NPCData, DayRules)
│   ├── game/ (RuleEngine, DocumentGenerator, NPCGenerator, Economy, FamilyManager, EventSystem)
│   └── ui/ (DeskController, DialogManager, DraggableDocument)
├── autoload/ (GameState, GameFlow, AudioManager, TransitionManager, SaveManager)
├── data/ (rules/*.tres, names.json, countries.json, translations.csv)
├── assets/ (sprites, audio, fonts, themes, shaders)
└── tests/ (test_rule_engine.gd, test_economy.gd)
```

스크립트 ~30개, 씬 ~25개, 데이터 ~35개. 중소 규모 Godot 프로젝트의 모범 구조.
