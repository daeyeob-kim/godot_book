# Chapter 12. 씬 전환과 게임 흐름

웹에서 React Router나 Rails 라우팅이 페이지 간 전환을 관리하듯, Godot에서는 씬 전환 시스템이 게임 화면 간 이동을 관리한다. Papers, Please의 게임 흐름 — 타이틀 → 브리핑 → 게임플레이 → 결산 → 다음 날 — 을 어떻게 구현하는지 배운다.

---

**이 장에서 다루는 내용:**
- 씬 전환 기본과 전환 효과
- 게임 흐름 상태 머신 설계
- TransitionManager Autoload 구현
