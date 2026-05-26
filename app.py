import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="🍞 빵쌤의 국어 수업용 블로그",
    page_icon="🍞",
    layout="wide"
)

st.markdown("""
<style>
    .block-container { padding: 0 !important; max-width: 100% !important; }
    header { display: none !important; }
    #MainMenu { display: none !important; }
    footer { display: none !important; }
</style>
""", unsafe_allow_html=True)

html_code = """
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🍞 빵쌤의 국어 수업용 블로그</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Malgun Gothic','Apple SD Gothic Neo',sans-serif;background:#f4f4f4;color:#333}
.blog-wrap{background:#f4f4f4;padding-bottom:60px}
.blog-header{background:#03c75a;padding:10px 20px;display:flex;align-items:center;justify-content:space-between}
.blog-header-logo{color:#fff;font-size:20px;font-weight:700}
.blog-header-sub{color:rgba(255,255,255,0.85);font-size:13px;margin-left:10px}
.reset-btn{background:rgba(255,255,255,0.2);color:#fff;border:1px solid rgba(255,255,255,0.5);padding:5px 14px;border-radius:4px;font-size:12px;cursor:pointer;font-family:inherit;display:flex;align-items:center;gap:5px}
.reset-btn:hover{background:rgba(255,255,255,0.35)}
.blog-profile-bar{background:#fff;border-bottom:1px solid #e5e5e5;padding:14px 20px;display:flex;align-items:center;gap:12px}
.blog-avatar{width:44px;height:44px;border-radius:50%;background:#d4f0e0;display:flex;align-items:center;justify-content:center;font-size:20px;flex-shrink:0}
.blog-nick{font-size:14px;font-weight:700;color:#222}
.blog-desc{font-size:12px;color:#999;margin-top:2px}
.blog-content{max-width:720px;margin:12px auto 0;background:#fff;border:1px solid #e5e5e5}
.post-header{padding:22px 22px 0}
.post-category{font-size:12px;color:#03c75a;font-weight:700;margin-bottom:7px}
.post-title{font-size:20px;font-weight:700;color:#111;line-height:1.4;margin-bottom:10px}
.post-meta{font-size:12px;color:#bbb;display:flex;gap:14px;padding-bottom:14px;border-bottom:1px solid #f0f0f0}
.post-body{padding:18px 22px;font-size:14px;line-height:1.95;color:#333}
.post-body p{margin-bottom:14px}
.hl{background:#fffde7;padding:1px 4px;border-radius:3px}
.photo-block{margin:18px 0;border-radius:8px;overflow:hidden;background:#efefef;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:6px;padding:32px 0}
.photo-block .photo-icon{font-size:52px}
.photo-block .photo-txt{font-size:12px;color:#aaa}
.photo-caption{font-size:12px;color:#999;text-align:center;margin-top:-10px;margin-bottom:12px}
.photo-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:18px 0}
.photo-grid .photo-block{margin:0;padding:24px 0}
.photo-grid .photo-block .photo-icon{font-size:36px}
.tag-row{padding:10px 22px;border-top:1px solid #f0f0f0;display:flex;flex-wrap:wrap;gap:6px}
.tag{font-size:12px;color:#03c75a;background:#f0fdf5;padding:3px 10px;border-radius:99px;border:1px solid #c8f0d8}
.reaction-bar{padding:14px 22px;border-top:1px solid #f0f0f0;border-bottom:1px solid #f0f0f0;display:flex;gap:12px;align-items:center}
.react-btn{font-size:13px;color:#888;background:none;border:1px solid #e5e5e5;padding:5px 14px;border-radius:99px;cursor:pointer;display:flex;align-items:center;gap:5px;font-family:inherit}
.react-btn.active{background:#f0fdf5;border-color:#03c75a;color:#03c75a}
.view-count{font-size:12px;color:#ccc;margin-left:auto}
.comment-section{padding:18px 22px}
.comment-section-title{font-size:14px;font-weight:700;color:#222;margin-bottom:14px}
.role-label{font-size:13px;color:#444;margin-bottom:8px;font-weight:500}
.role-btns{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}
.role-btn{font-size:13px;padding:6px 15px;border-radius:99px;border:1.5px solid #ddd;background:#fff;cursor:pointer;color:#555;font-family:inherit;transition:all 0.12s}
.role-btn.sel-y{border-color:#e74c3c;background:#fff5f5;color:#c0392b;font-weight:700}
.role-btn.sel-p{border-color:#2980b9;background:#ebf5fb;color:#1a5276;font-weight:700}
.role-btn.sel-t{border-color:#8e44ad;background:#f5eef8;color:#6c3483;font-weight:700}
.role-hint{font-size:12px;color:#555;margin-bottom:12px;padding:9px 12px;background:#f8fff9;border-radius:6px;border-left:3px solid #03c75a;line-height:1.65}
.c-input-wrap{display:flex;flex-direction:column;gap:8px;margin-bottom:18px}
.c-nick{font-size:13px;padding:7px 10px;border:1px solid #ddd;border-radius:6px;outline:none;font-family:inherit;width:200px}
.c-nick:focus{border-color:#03c75a}
.c-ta{width:100%;font-size:13px;padding:9px 12px;border:1px solid #ddd;border-radius:6px;resize:vertical;min-height:80px;outline:none;line-height:1.6;font-family:inherit}
.c-ta:focus{border-color:#03c75a}
.c-submit{align-self:flex-end;font-size:13px;padding:8px 20px;background:#03c75a;color:#fff;border:none;border-radius:6px;cursor:pointer;font-weight:700;font-family:inherit}
.c-submit:hover{background:#02b350}
.c-list{display:flex;flex-direction:column}
.c-item{padding:13px 0;border-top:1px solid #f5f5f5}
.c-item:first-child{border-top:none}
.c-top{display:flex;align-items:center;gap:8px;margin-bottom:5px;flex-wrap:wrap}
.c-av{width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:13px;flex-shrink:0}
.av-y{background:#fde8e8;color:#c0392b}
.av-p{background:#d6eaf8;color:#1a5276}
.av-t{background:#e8daef;color:#6c3483}
.av-d{background:#e8e8e8;color:#666}
.c-author{font-size:13px;font-weight:700;color:#222}
.c-badge{font-size:11px;padding:2px 8px;border-radius:99px}
.b-y{background:#fde8e8;color:#c0392b;border:1px solid #f5b7b1}
.b-p{background:#d6eaf8;color:#1a5276;border:1px solid #a9cce3}
.b-t{background:#e8daef;color:#6c3483;border:1px solid #c39bd3}
.c-time{font-size:11px;color:#ccc;margin-left:auto}
.c-text{font-size:13px;color:#333;line-height:1.7;padding-left:36px}
</style>
</head>
<body>
<div class="blog-wrap">

  <div class="blog-header">
    <div style="display:flex;align-items:center">
      <span class="blog-header-logo">N blog</span>
      <span class="blog-header-sub">🍞 빵쌤의 국어 수업용 블로그</span>
    </div>
    <button class="reset-btn" onclick="resetAll()">&#x21BB; 수업 전 초기화</button>
  </div>

  <div class="blog-profile-bar">
    <div class="blog-avatar">🍽️</div>
    <div>
      <div class="blog-nick">맛있는거탐험대 · 계룡이의 일상</div>
      <div class="blog-desc">먹고 마시고 즐기는 평범한 직장인의 솔직 맛집 후기 블로그 🍴</div>
    </div>
  </div>

  <div class="blog-content">
    <div class="post-header">
      <div class="post-category">맛집 후기</div>
      <div class="post-title">드디어 가봤다!! SNS에서 난리난 그 피자집 솔직 후기 (줄 서서 먹을 가치 있나? 🤔)</div>
      <div class="post-meta">
        <span>2025. 05. 14.</span>
        <span>조회 3,214</span>
        <span>댓글 <span id="ccount-top">23</span></span>
      </div>
    </div>

    <div class="post-body">
      <p>안녕하세요 여러분~ 계룡이예요 🙋</p>
      <p>요즘 인스타랑 틱톡에 이 피자집이 계속 뜨더라고요. 친구들이 "거기 진짜 맛있어", "나 벌써 세 번 갔어" 이러길래 저번 주말에 드디어 다녀왔어요!! 결론부터 말하면... 기대 이상이었습니다 😭👍</p>

      <div class="photo-block">
        <span class="photo-icon">🏠</span>
        <span class="photo-txt">가게 외관 · 브릭 벽에 우드 인테리어, 식물 가득!</span>
      </div>
      <p class="photo-caption">▲ 들어서자마자 "여기 분위기 실화냐..." 싶었어요</p>

      <p>가게 분위기가 너무 예뻐요. 유럽 골목 피자 가게 느낌? 벽돌 벽에 나무 선반, 아늑한 조명까지 들어가자마자 사진 찍고 싶어지는 공간이었어요.</p>
      <p>메뉴판을 보는 순간 선택 장애가 왔어요 😅 클래식한 마르게리따부터 시그니처 피자, 파스타, 샐러드까지 종류가 꽤 많았어요. 저는 친구랑 피자 두 판에 음료 시켰어요.</p>

      <div class="photo-block">
        <span class="photo-icon">🍕</span>
        <span class="photo-txt">트러플 버섯 피자 · 비주얼부터 범상치 않음</span>
      </div>
      <p class="photo-caption">▲ 제가 시킨 <span class="hl">트러플 버섯 피자</span>. 도우가 얇고 바삭한데 안은 쫄깃해요!</p>

      <p>제가 선택한 <span class="hl">트러플 버섯 피자</span>가 대박이었어요. 트러플 향이 은은하게 나면서 버섯이랑 치즈랑 조화가 완벽했고, 친구가 시킨 <span class="hl">고르곤졸라 꿀 피자</span>도 달달하면서 짭조름한 게 계속 손이 갔어요.</p>

      <div class="photo-grid">
        <div class="photo-block">
          <span class="photo-icon">🍕</span>
          <span class="photo-txt">고르곤졸라 꿀 피자</span>
        </div>
        <div class="photo-block">
          <span class="photo-icon">🍋</span>
          <span class="photo-txt">자체 제작 레모네이드</span>
        </div>
      </div>

      <p>솔직히 가격이 좀 있나 싶었는데, 재료가 신선하고 양도 충분해서 먹고 나서는 납득이 됐어요. 아쉬웠던 건 주말 점심이라 사람이 많아서 자리가 금방 차더라고요. 그래도 회전은 빠른 편이었어요!</p>
      <p>데이트 코스로도, 친구들이랑도 너무 좋을 것 같아요. 다음엔 부모님 모시고 한 번 더 오고 싶은 집이에요 😊 방문하실 분들 참고하세요~ 이상 계룡이였습니다!</p>
    </div>

    <div class="tag-row">
      <span class="tag">#피자맛집</span>
      <span class="tag">#트러플피자</span>
      <span class="tag">#데이트코스</span>
      <span class="tag">#분위기맛집</span>
      <span class="tag">#맛있는거탐험대</span>
    </div>

    <div class="reaction-bar">
      <button class="react-btn" id="like-btn" onclick="toggleLike()">&#9825; <span id="like-count">174</span></button>
      <button class="react-btn">&#128278; 스크랩</button>
      <span class="view-count">조회수 3,214</span>
    </div>

    <div class="comment-section">
      <div class="comment-section-title">댓글 <span id="ccount">23</span>개</div>
      <div class="role-label">내 역할을 먼저 선택하세요</div>
      <div class="role-btns">
        <button class="role-btn" id="rb-y" onclick="selectRole('y')">🎬 맛집 탐방 유튜버</button>
        <button class="role-btn" id="rb-p" onclick="selectRole('p')">👨‍👩‍👧 가족 외식 찾는 부모님</button>
        <button class="role-btn" id="rb-t" onclick="selectRole('t')">✈️ 외국인 관광객</button>
      </div>
      <div class="role-hint" id="role-hint">역할을 선택하면 그 입장에서 생각해볼 포인트를 알려드려요!</div>
      <div class="c-input-wrap">
        <input class="c-nick" id="nick" placeholder="이름 (예: 3모둠 김민준)" maxlength="20">
        <textarea class="c-ta" id="cta" placeholder="내 역할 입장에서 이 글을 읽고 아쉬웠던 점, 더 알고 싶었던 정보를 댓글로 달아보세요!" maxlength="300"></textarea>
        <button class="c-submit" onclick="submitComment()">댓글 등록</button>
      </div>
      <div id="c-list">
        <div class="c-item">
          <div class="c-top"><div class="c-av av-d">😋</div><span class="c-author">맛집러버99</span><span class="c-time">2025.05.14</span></div>
          <div class="c-text">저도 다녀왔는데 진짜 맛있더라고요!! 고르곤졸라 강추예요 ㅠㅠ</div>
        </div>
        <div class="c-item">
          <div class="c-top"><div class="c-av av-d">🙂</div><span class="c-author">서울먹방일기</span><span class="c-time">2025.05.14</span></div>
          <div class="c-text">혹시 주차 가능한가요? 차 끌고 가려고요~</div>
        </div>
        <div class="c-item">
          <div class="c-top"><div class="c-av av-d">👩</div><span class="c-author">삼식이엄마</span><span class="c-time">2025.05.15</span></div>
          <div class="c-text">아이들이랑 가도 괜찮을까요? 어린이 메뉴 있는지 궁금해요!</div>
        </div>
      </div>
    </div>
  </div>
</div>

<script>
var role='',likeOn=false,cnt=23;
var roles={
  y:{label:'맛집 탐방 유튜버',hint:'유튜버 입장: 이 가게에서 영상을 찍을 수 있을지 생각해보세요. 가게 위치, 운영 시간, 연락처, 촬영 분위기 등 콘텐츠 제작에 필요한 정보가 이 글에 있었나요?',av:'av-y',badge:'b-y',sel:'sel-y',em:'🎬'},
  p:{label:'가족 외식 찾는 부모님',hint:'부모님 입장: 아이들을 데리고 갈 수 있을지 판단해보세요. 위치, 가격대, 주차, 어린이 메뉴, 영업시간 등 가족 외식 결정에 필요한 정보가 이 글에 있었나요?',av:'av-p',badge:'b-p',sel:'sel-p',em:'👨‍👩‍👧'},
  t:{label:'외국인 관광객',hint:'외국인 관광객 입장: 이 글만 보고 가게를 찾아갈 수 있을까요? 주소, 교통편, 영어 메뉴 여부, 가격 등 외국인에게 꼭 필요한 정보가 있었나요?',av:'av-t',badge:'b-t',sel:'sel-t',em:'✈️'}
};
var defaultHTML=document.getElementById('c-list').innerHTML;

function selectRole(r){
  role=r;
  ['y','p','t'].forEach(function(k){document.getElementById('rb-'+k).className='role-btn'+(k===r?' '+roles[k].sel:'');});
  document.getElementById('role-hint').textContent=roles[r].hint;
  document.getElementById('cta').placeholder=roles[r].label+' 입장에서: 이 글에서 아쉬웠던 점, 더 필요한 정보를 댓글로 남겨보세요!';
}

function submitComment(){
  var n=document.getElementById('nick').value.trim();
  var t=document.getElementById('cta').value.trim();
  if(!n){alert('이름을 입력해주세요!');return;}
  if(!t){alert('댓글 내용을 입력해주세요!');return;}
  var cfg=role?roles[role]:null;
  var el=document.createElement('div');
  el.className='c-item';
  el.innerHTML='<div class="c-top"><div class="c-av '+(cfg?cfg.av:'av-d')+'">'+(cfg?cfg.em:'🙂')+'</div><span class="c-author">'+n+'</span>'+(cfg?'<span class="c-badge '+cfg.badge+'">'+cfg.label+'</span>':'')+'<span class="c-time">방금</span></div><div class="c-text">'+t+'</div>';
  var list=document.getElementById('c-list');
  list.insertBefore(el,list.firstChild);
  cnt++;
  document.getElementById('ccount').textContent=cnt;
  document.getElementById('ccount-top').textContent=cnt;
  document.getElementById('cta').value='';
  document.getElementById('nick').value='';
}

function toggleLike(){
  likeOn=!likeOn;
  document.getElementById('like-btn').className='react-btn'+(likeOn?' active':'');
  document.getElementById('like-count').textContent=likeOn?175:174;
}

function resetAll(){
  if(!confirm('댓글을 초기화할까요?\\n학생들이 남긴 댓글이 모두 삭제됩니다.'))return;
  cnt=23;
  document.getElementById('ccount').textContent=23;
  document.getElementById('ccount-top').textContent=23;
  document.getElementById('c-list').innerHTML=defaultHTML;
  role='';
  ['y','p','t'].forEach(function(k){document.getElementById('rb-'+k).className='role-btn';});
  document.getElementById('role-hint').textContent='역할을 선택하면 그 입장에서 생각해볼 포인트를 알려드려요!';
  document.getElementById('cta').placeholder='내 역할 입장에서 이 글을 읽고 아쉬웠던 점, 더 알고 싶었던 정보를 댓글로 달아보세요!';
  document.getElementById('nick').value='';
  document.getElementById('cta').value='';
  likeOn=false;
  document.getElementById('like-btn').className='react-btn';
  document.getElementById('like-count').textContent=174;
  alert('초기화 완료! 새 수업을 시작할 준비가 됐어요 😊');
}
</script>
</body>
</html>
"""

components.html(html_code, height=2600, scrolling=True)
