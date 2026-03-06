#!/bin/bash
# Session Workspace Skill - 简化发布步骤脚本
# 用途：列出手动上传到 GitHub 的所有步骤

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Session Workspace Skill - 发布准备完成！${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""

echo -e "${BLUE}📁 发布目录：${NC}"
pwd
echo ""

echo -e "${YELLOW}📋 文件清单：${NC}"
echo ""
echo "✅ 核心文件（必需）："
echo "   1. SKILL.md          - Skill 定义"
echo "   2. README.md         - 使用说明"
echo "   3. LICENSE          - MIT 许可证"
echo ""
echo "✅ 核心模块（必需）："
echo "   4. scripts/session_workspace.py"
echo ""

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}手动发布步骤（5步）${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

echo -e "${YELLOW}第 1 步：创建 GitHub 仓库${NC}"
echo ""
echo "1. 访问：https://github.com/new"
echo "2. 填写仓库信息："
echo "   Repository name: ${GREEN}session-workspace-skill${NC}"
echo "   Description: ${BLUE}Organize files by session ID to prevent workspace clutter...${NC}"
echo "   Public: ${GREEN}✅ 选择 Public${NC}"
echo "3. 点击 'Create repository'"
echo ""

echo -e "${YELLOW}第 2 步：上传核心文件${NC}"
echo ""
echo "在仓库页面点击 'Upload files' 或使用 Git："
echo ""
echo "必须上传："
echo "   ${GREEN}✓${NC} SKILL.md"
echo "   ${GREEN}✓${NC} README.md"
echo "   ${GREEN}✓${NC} LICENSE"
echo "   ${GREEN}✓${NC} scripts/ (整个目录)"
echo ""

echo -e "${YELLOW}第 3 步：验证文件${NC}"
echo ""
echo "检查仓库页面，确认所有文件已上传："
echo "   ${GREEN}✓${NC} SKILL.md 在根目录"
echo "   ${GREEN}✓${NC} README.md 在根目录"
echo "   ${GREEN}✓${NC} LICENSE 在根目录"
echo "   ${GREEN}✓${NC} scripts/ 目录存在，包含 session_workspace.py"
echo ""

echo -e "${YELLOW}第 4 步：在 skills.sh 可用${NC}"
echo ""
echo "1. 访问：https://skills.sh/"
echo "2. 搜索：session-workspace"
echo "3. 等待 skill 出现在搜索结果"
echo "   （可能需要等待一段时间）"
echo ""

echo -e "${YELLOW}第 5 步：验证安装${NC}"
echo ""
echo "用户可以通过以下命令安装："
echo ""
echo -e "${BLUE}npx skills add YOUR_USERNAME/session-workspace-skill${NC}"
echo ""
echo "自己安装一次触发追踪："
echo -e "${GREEN}npx skills add YOUR_USERNAME/session-workspace-skill${NC}"
echo ""

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}📋 替代方案：使用 Git${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

echo "如果已安装 GitHub CLI (gh):"
echo "  1. cd /tmp/session-workspace-skill-pub"
echo "  2. git init"
echo "  3. git branch -M main"
echo "  4. git add ."
echo "  5. git commit -m \"Initial commit: Session Workspace Skill\""
echo "  6. git remote add origin https://github.com/YOUR_USERNAME/session-workspace-skill.git"
echo "  7. git push -u origin main"
echo ""

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}📋 快速检查清单${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

echo "发布前确认："
echo "  ${GREEN}✓${NC} 仓库名称：session-workspace-skill"
echo "  ${GREEN}✓${NC} 仓库类型：Public"
echo "  ${GREEN}✓${NC} 包含 SKILL.md"
echo "  ${GREEN}✓${NC} 包含 README.md"
echo "  ${GREEN}✓${NC} 包含 LICENSE"
echo "  ${GREEN}✓${NC} 包含 scripts/session_workspace.py"
echo ""

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}🎉 准备完成！${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

echo -e "${GREEN}你的 skill 已准备好发布到 skills.sh！${NC}"
echo ""
echo "📂 发布目录：/tmp/session-workspace-skill-pub"
echo "📄 详细指南："
echo -e "   ${BLUE}cat /home/kong/.copaw/session_workspaces/1772781803846/outputs/MANUAL_PUBLISH_GUIDE.md${NC}"
echo ""
