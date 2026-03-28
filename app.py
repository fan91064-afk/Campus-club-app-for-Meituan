import streamlit as st
st.set_page_config(page_title="校园社团平台", layout="wide")
import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="高校社团招新与智能匹配平台", page_icon="🎓", layout="wide")

def init_data():
    if "users" not in st.session_state:
        st.session_state.users = {
            "s1": {
                "name": "张三",
                "major": "计算机科学与技术",
                "grade": "大一",
                "mbti": "ENFP",
                "interest_tags": ["技术", "设计", "创业"],
                "skills": ["Python", "PPT", "短视频剪辑"],
                "resume": "",
                "favorites": [],
                "joined_clubs": [],
                "reviews": [],
            }
        }
    if "clubs" not in st.session_state:
        st.session_state.clubs = [
            {
                "id": "c1",
                "name": "人工智能协会",
                "logo": "🤖",
                "rating": 4.8,
                "description": "面向对 AI、编程、项目实践感兴趣的同学，定期举办算法入门、项目实战和比赛分享。",
                "tags": ["技术", "学术", "创业"],
                "members": [
                    {"name": "王学长", "contact": "wx-ai-001"},
                    {"name": "李学姐", "contact": "wx-ai-002"},
                ],
                "activities": [
                    {"title": "AI 入门训练营", "content": "Python + 机器学习基础", "date": "2026-04-10"},
                    {"title": "项目路演夜", "content": "社团项目展示与点评", "date": "2026-04-18"},
                ],
                "reviews": ["技术氛围很好，适合想做项目的新生。", "学长学姐愿意带人。"],
                "views": 120,
                "applicants": 18,
                "certified": True,
            },
            {
                "id": "c2",
                "name": "青年传媒社",
                "logo": "🎥",
                "rating": 4.6,
                "description": "负责校园宣传、短视频拍摄、公众号运营和活动海报设计。",
                "tags": ["设计", "音乐", "公益"],
                "members": [
                    {"name": "陈学长", "contact": "wx-media-001"},
                    {"name": "周学姐", "contact": "wx-media-002"},
                ],
                "activities": [
                    {"title": "迎新短视频制作", "content": "校园宣传片拍摄与剪辑", "date": "2026-04-12"},
                    {"title": "公众号排版工作坊", "content": "新媒体内容与视觉排版", "date": "2026-04-20"},
                ],
                "reviews": ["适合喜欢表达和设计的同学。"],
                "views": 90,
                "applicants": 25,
                "certified": True,
            },
            {
                "id": "c3",
                "name": "志愿服务中心",
                "logo": "❤️",
                "rating": 4.7,
                "description": "组织公益活动、社区服务与校园志愿项目。",
                "tags": ["公益", "组织", "学术"],
                "members": [
                    {"name": "赵学长", "contact": "wx-vol-001"},
                ],
                "activities": [
                    {"title": "社区助老活动", "content": "周末志愿服务", "date": "2026-04-14"},
                ],
                "reviews": ["活动很有意义，人也很温暖。"],
                "views": 45,
                "applicants": 8,
                "certified": False,
            },
        ]
    if "applications" not in st.session_state:
        st.session_state.applications = [
            {"id": "a1", "user_id": "s1", "club_id": "c2", "status": "已投", "interview_time": "2026-04-15 19:00"},
            {"id": "a2", "user_id": "s1", "club_id": "c1", "status": "面试", "interview_time": "2026-04-15 19:30"},
        ]
    if "complaints" not in st.session_state:
        st.session_state.complaints = [
            {"club": "志愿服务中心", "content": "收费说明不够清晰", "status": "未处理"}
        ]
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = {
            "人工智能协会": ["王学长：欢迎新同学来提问～"],
            "青年传媒社": ["周学姐：明天晚上有宣讲，记得来。"],
        }

def recommend_score(user, club):
    interest_overlap = len(set(user["interest_tags"]) & set(club["tags"]))
    skill_bonus = 1 if ("Python" in user["skills"] and "技术" in club["tags"]) or ("短视频剪辑" in user["skills"] and "设计" in club["tags"]) else 0
    activity_score = min(club["views"] / 120, 1.0)
    rating_score = club["rating"] / 5.0
    cold_bonus = 1 / max(club["applicants"], 1)
    score = interest_overlap * 0.5 + skill_bonus * 0.2 + activity_score * 0.1 + rating_score * 0.15 + cold_bonus * 0.05
    return round(score * 100 / 2.0, 1)

def explain_recommendation(user, club):
    overlap = list(set(user["interest_tags"]) & set(club["tags"]))
    if overlap:
        reason = f"你的兴趣标签 {', '.join(overlap)} 和该社团高度匹配。"
    else:
        reason = "该社团能补足你当前未探索的方向。"
    if "技术" in club["tags"]:
        growth = "加入后可提升项目实践、编程与技术协作能力。"
    elif "设计" in club["tags"]:
        growth = "加入后可提升内容表达、视觉设计和宣传策划能力。"
    else:
        growth = "加入后可提升组织协调、沟通协作和公益实践能力。"
    return reason + growth

def ai_resume(user, target_club_name=None):
    motivation = f"希望加入{target_club_name}，在真实活动与团队协作中提升能力。" if target_club_name else "希望加入适合自己的社团，在实践中持续成长。"
    return {
        "summary": f"我是一名{user['grade']}{user['major']}学生，MBTI 为 {user['mbti']}，对{ '、'.join(user['interest_tags']) }方向有较强兴趣，愿意主动学习并参与团队协作。",
        "skills": [f"掌握{skill}相关基础能力" for skill in user["skills"]],
        "experiences": [
            "具备良好的执行力和学习意愿，愿意在社团活动中承担具体工作。",
            "能够结合个人兴趣与已有技能参与项目、活动或内容制作。"
        ],
        "motivation": motivation
    }

def ai_growth(user):
    joined = "、".join(user["joined_clubs"]) if user["joined_clubs"] else "暂无"
    return {
        "profile": f"你当前偏向 {user['mbti']} 类型，兴趣集中在 {', '.join(user['interest_tags'])}，适合先从项目参与和协作型岗位切入。",
        "stages": [
            "阶段1：先加入 1-2 个最匹配社团，建立参与感。",
            "阶段2：在活动中承担具体任务，如宣传、组织或项目协作。",
            "阶段3：争取小组负责人或项目负责角色，沉淀成果。",
            "阶段4：把社团成果转化为简历亮点与职业方向探索。"
        ],
        "skills": ["沟通协作", "执行力", "内容表达", "项目实践"],
        "career": ["产品运营", "新媒体运营", "技术实践", "活动策划"],
        "resume_tip": f"你目前已加入：{joined}。建议把活动成果量化写进简历。"
    }

def detect_conflicts(apps):
    parsed = []
    for app in apps:
        if app["interview_time"]:
            try:
                dt = datetime.strptime(app["interview_time"], "%Y-%m-%d %H:%M")
                parsed.append((app["id"], app["club_id"], dt))
            except:
                pass
    conflicts = []
    for i in range(len(parsed)):
        for j in range(i+1, len(parsed)):
            if abs((parsed[i][2] - parsed[j][2]).total_seconds()) < 3600:
                conflicts.append((parsed[i][1], parsed[j][1]))
    return conflicts

def get_club_by_id(club_id):
    for c in st.session_state.clubs:
        if c["id"] == club_id:
            return c
    return None

def render_club_card(club, user=None, key_prefix=""):
    score = recommend_score(user, club) if user else None
    with st.container(border=True):
        cols = st.columns([1, 4, 2])
        cols[0].markdown(f"<h1 style='text-align:center'>{club['logo']}</h1>", unsafe_allow_html=True)
        cols[1].subheader(club["name"])
        cols[1].caption(f"评分：⭐ {club['rating']} | 标签：{' / '.join(club['tags'])}")
        if user:
            cols[1].write(f"AI推荐理由：{explain_recommendation(user, club)}")
        cols[2].metric("匹配度" if user else "报名人数", f"{score}%" if user else club["applicants"])
        return st.button(f"查看 {club['name']}", key=f"{key_prefix}_view_{club['id']}")

def role_select():
    st.title("高校社团招新与智能匹配平台")
    st.caption("这是可直接操作的界面，不是 Swagger 接口文档。")
    st.markdown("### 请选择身份入口")
    c1, c2, c3 = st.columns(3)
    if c1.button("我是新生", use_container_width=True):
        st.session_state.role = "student"
        st.rerun()
    if c2.button("我是社团", use_container_width=True):
        st.session_state.role = "club"
        st.rerun()
    if c3.button("我是老师", use_container_width=True):
        st.session_state.role = "admin"
        st.rerun()

def student_ui():
    user = st.session_state.users["s1"]
    st.title("新生端")
    if st.button("← 返回角色选择"):
        st.session_state.role = None
        st.rerun()

    with st.expander("首次流程：兴趣测评 + 简历", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            user["mbti"] = st.selectbox("MBTI", ["ENFP","INTJ","ENTP","ISFJ","INFJ","ESTJ","INFP"], index=0)
            user["interest_tags"] = st.multiselect("兴趣标签", ["技术","设计","运动","音乐","创业","公益","学术","游戏","组织"], default=user["interest_tags"])
        with col2:
            user["skills"] = st.multiselect("技能标签", ["Python","PPT","短视频剪辑","海报设计","写作","沟通","组织"], default=user["skills"])
            resume_target = st.selectbox("目标社团（用于 AI 定制简历）", ["通用"] + [c["name"] for c in st.session_state.clubs])
        if st.button("AI 生成简历"):
            result = ai_resume(user, None if resume_target == "通用" else resume_target)
            user["resume"] = "\n".join([
                f"自我介绍：{result['summary']}",
                "技能总结：" + "；".join(result["skills"]),
                "经历亮点：" + "；".join(result["experiences"]),
                f"申请动机：{result['motivation']}",
            ])
            st.success("已生成简历，可在“我的”里查看。")

    tab1, tab2, tab3, tab4 = st.tabs(["社团", "进度", "聊天", "我的"])

    with tab1:
        sub1, sub2 = st.tabs(["推荐", "全部"])
        with sub1:
            ranked = sorted(st.session_state.clubs, key=lambda c: recommend_score(user, c), reverse=True)
            for club in ranked:
                if render_club_card(club, user, key_prefix="recommend"):
                    st.session_state.selected_club = club["id"]
        with sub2:
            keyword = st.text_input("搜索社团名称或标签")
            clubs = st.session_state.clubs
            if keyword:
                clubs = [c for c in clubs if keyword.lower() in c["name"].lower() or any(keyword in t for t in c["tags"])]
            for club in clubs:
                if render_club_card(club, user, key_prefix="all"):
                    st.session_state.selected_club = club["id"]

        if st.session_state.get("selected_club"):
            club = get_club_by_id(st.session_state.selected_club)
            st.divider()
            st.header(f"{club['logo']} {club['name']}")
            st.write(f"评分：⭐ {club['rating']}")
            st.write(club["description"])
            st.write("**成员**")
            for m in club["members"]:
                st.write(f"- {m['name']}（联系方式：{m['contact']}）")
            st.write("**精彩活动**")
            for a in club["activities"]:
                st.write(f"- {a['title']}｜{a['date']}｜{a['content']}")
            st.write("**学长学姐评价**")
            for r in club["reviews"]:
                st.write(f"- {r}")
            c1, c2 = st.columns(2)
            if c1.button("申请加入", key=f"apply_{club['id']}"):
                new_id = f"a{len(st.session_state.applications)+1}"
                interview = (datetime.now() + timedelta(days=1, hours=len(st.session_state.applications))).strftime("%Y-%m-%d %H:%M")
                st.session_state.applications.append({
                    "id": new_id, "user_id": "s1", "club_id": club["id"], "status": "已投", "interview_time": interview
                })
                club["applicants"] += 1
                st.success("申请已提交。")
            if c2.button("收藏", key=f"fav_{club['id']}"):
                if club["id"] not in user["favorites"]:
                    user["favorites"].append(club["id"])
                st.success("已收藏。")

    with tab2:
        st.subheader("报名进度")
        my_apps = [a for a in st.session_state.applications if a["user_id"] == "s1"]
        for app in my_apps:
            club = get_club_by_id(app["club_id"])
            with st.container(border=True):
                st.write(f"**{club['name']}**")
                st.write(f"状态：{app['status']}")
                st.write(f"面试时间：{app['interview_time']}")
        conflicts = detect_conflicts(my_apps)
        if conflicts:
            names = [(get_club_by_id(a)["name"], get_club_by_id(b)["name"]) for a,b in conflicts]
            for pair in names:
                st.warning(f"面试时间冲突提醒：{pair[0]} 与 {pair[1]} 的面试时间相近。")
        else:
            st.success("当前没有面试时间冲突。")

    with tab3:
        st.subheader("社团聊天群")
        for group, messages in st.session_state.chat_messages.items():
            with st.expander(group):
                for m in messages:
                    st.write(m)
                new_msg = st.text_input(f"发送消息到 {group}", key=f"msg_{group}")
                if st.button("发送", key=f"send_{group}"):
                    if new_msg.strip():
                        st.session_state.chat_messages[group].append(f"我：{new_msg}")
                        st.rerun()

    with tab4:
        st.subheader("我的")
        st.write(f"**兴趣标签**：{', '.join(user['interest_tags'])}")
        st.write(f"**技能标签**：{', '.join(user['skills'])}")
        st.write("**我的简历**")
        user["resume"] = st.text_area("简历内容", value=user["resume"], height=180)
        if st.button("生成成长路径"):
            growth = ai_growth(user)
            st.session_state.growth = growth
        if st.session_state.get("growth"):
            growth = st.session_state.growth
            st.write("**AI成长路径**")
            st.info(growth["profile"])
            for s in growth["stages"]:
                st.write(f"- {s}")
            st.write("**推荐提升能力**：" + "、".join(growth["skills"]))
            st.write("**职业方向**：" + "、".join(growth["career"]))
            st.write("**简历建议**：" + growth["resume_tip"])
        st.write("**收藏社团**")
        fav_names = [get_club_by_id(cid)["name"] for cid in user["favorites"]]
        st.write("、".join(fav_names) if fav_names else "暂无")
        st.write("**已加入社团**")
        st.write("、".join(user["joined_clubs"]) if user["joined_clubs"] else "暂无")

def club_ui():
    st.title("社团端")
    if st.button("← 返回角色选择"):
        st.session_state.role = None
        st.rerun()
    club = st.selectbox("选择社团身份", st.session_state.clubs, format_func=lambda x: x["name"])
    tabs = st.tabs(["数据看板", "候选人管理", "展示页编辑", "通知"])
    with tabs[0]:
        c1, c2, c3 = st.columns(3)
        c1.metric("浏览量", club["views"])
        c2.metric("报名人数", club["applicants"])
        c3.metric("转化率", f"{round((club['applicants']/max(club['views'],1))*100, 1)}%")
    with tabs[1]:
        apps = [a for a in st.session_state.applications if a["club_id"] == club["id"]]
        for app in apps:
            user = st.session_state.users[app["user_id"]]
            with st.container(border=True):
                st.write(f"**{user['name']}**｜{user['major']}｜匹配度：{recommend_score(user, club)}%")
                st.write(user["resume"] or "暂无简历")
                new_status = st.selectbox("状态", ["筛选中", "已投", "面试", "已录取", "已拒绝"], index=["筛选中", "已投", "面试", "已录取", "已拒绝"].index(app["status"]) if app["status"] in ["筛选中", "已投", "面试", "已录取", "已拒绝"] else 0, key=f"status_{app['id']}")
                if st.button("更新状态", key=f"update_{app['id']}"):
                    app["status"] = new_status
                    if new_status == "已录取" and club["name"] not in user["joined_clubs"]:
                        user["joined_clubs"].append(club["name"])
                    st.success("状态已更新。")
    with tabs[2]:
        club["description"] = st.text_area("简介", value=club["description"], height=120)
        club["tags"] = st.multiselect("标签", ["技术","设计","运动","音乐","创业","公益","学术","游戏","组织"], default=club["tags"])
        activity_title = st.text_input("新活动标题")
        activity_content = st.text_input("新活动内容")
        activity_date = st.date_input("活动日期")
        if st.button("发布活动"):
            club["activities"].append({"title": activity_title, "content": activity_content, "date": str(activity_date)})
            st.success("活动已发布。")
    with tabs[3]:
        st.write("自动通知示例：")
        st.write("- 面试通知：系统在状态变为“面试”时通知学生。")
        st.write("- 录取通知：系统在状态变为“已录取”时通知学生。")

def admin_ui():
    st.title("老师 / 管理员端")
    if st.button("← 返回角色选择"):
        st.session_state.role = None
        st.rerun()
    tabs = st.tabs(["社团审核", "投诉系统", "数据看板"])
    with tabs[0]:
        for club in st.session_state.clubs:
            c1, c2 = st.columns([4,1])
            c1.write(f"**{club['name']}**｜认证状态：{'已认证' if club['certified'] else '未认证'}")
            if c2.button("切换认证", key=f"cert_{club['id']}"):
                club["certified"] = not club["certified"]
                st.rerun()
    with tabs[1]:
        for cp in st.session_state.complaints:
            with st.container(border=True):
                st.write(f"社团：{cp['club']}")
                st.write(f"内容：{cp['content']}")
                cp["status"] = st.selectbox("处理状态", ["未处理","处理中","已完成"], index=["未处理","处理中","已完成"].index(cp["status"]), key=f"cp_{cp['club']}")
    with tabs[2]:
        total_apps = len(st.session_state.applications)
        avg_activity = round(sum(c["views"] for c in st.session_state.clubs) / max(len(st.session_state.clubs),1), 1)
        hot = sorted(st.session_state.clubs, key=lambda x: x["applicants"], reverse=True)
        c1, c2, c3 = st.columns(3)
        c1.metric("总报名人数", total_apps)
        c2.metric("社团平均活跃度", avg_activity)
        c3.metric("最热门社团", hot[0]["name"])
        st.write("**热门趋势**")
        for c in hot:
            st.write(f"- {c['name']}：{c['applicants']} 人报名")

init_data()

if "role" not in st.session_state:
    st.session_state.role = None

if st.session_state.role is None:
    role_select()
elif st.session_state.role == "student":
    student_ui()
elif st.session_state.role == "club":
    club_ui()
else:
    admin_ui()
