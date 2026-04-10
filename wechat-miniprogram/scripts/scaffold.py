#!/usr/bin/env python3
"""
Taro 项目脚手架

能力：生成符合最小结构要求的 Taro 项目骨架

用法：
    python scaffold.py --name my-app

输出：
    - 最小目录结构
    - 配置文件（已设置基础库 2.25.0）
    - 样式变量系统（支持深色模式）
    - 不包含任何组件模板或页面模板（由模型根据需求生成）
"""

import os
import json
import argparse
from pathlib import Path
from datetime import datetime


def create_project(name: str, path: str = None):
    """创建项目骨架"""
    
    project_path = Path(path) / name if path else Path.cwd() / name
    
    if project_path.exists():
        print(f"❌ 目录已存在: {project_path}")
        return False
    
    print(f"创建项目: {name}")
    print(f"路径: {project_path}")
    
    # 目录结构
    dirs = [
        'src/pages',
        'src/components',
        'src/services',
        'src/hooks',
        'src/utils',
        'src/styles',
        'src/assets',
        'config',
    ]
    for d in dirs:
        (project_path / d).mkdir(parents=True, exist_ok=True)
    
    # package.json
    (project_path / 'package.json').write_text(json.dumps({
        "name": name,
        "version": "1.0.0",
        "private": True,
        "scripts": {
            "build:weapp": "taro build --type weapp",
            "dev:weapp": "npm run build:weapp -- --watch",
            "build:h5": "taro build --type h5",
            "dev:h5": "npm run build:h5 -- --watch",
        },
        "dependencies": {
            "@tarojs/components": "^3.6.0",
            "@tarojs/taro": "^3.6.0",
            "@tarojs/runtime": "^3.6.0",
            "@tarojs/plugin-platform-weapp": "^3.6.0",
            "react": "^18.2.0",
        },
        "devDependencies": {
            "@tarojs/cli": "^3.6.0",
            "typescript": "^5.0.0",
            "sass": "^1.0.0",
        }
    }, indent=2), encoding='utf-8')
    
    # project.config.json
    (project_path / 'project.config.json').write_text(json.dumps({
        "miniprogramRoot": "dist/",
        "projectname": name,
        "appid": "touristappid",
        "libVersion": "2.25.0",
        "setting": {
            "urlCheck": False,
            "es6": False,
            "postcss": False,
            "minified": False,
        },
    }, indent=2), encoding='utf-8')
    
    # tsconfig.json
    (project_path / 'tsconfig.json').write_text(json.dumps({
        "compilerOptions": {
            "target": "ES2017",
            "module": "ESNext",
            "moduleResolution": "Node",
            "jsx": "react-jsx",
            "strict": True,
            "baseUrl": ".",
            "paths": {"@/*": ["./src/*"]},
        },
        "include": ["src/**/*"],
        "exclude": ["node_modules", "dist"],
    }, indent=2), encoding='utf-8')
    
    # config/index.ts
    (project_path / 'config' / 'index.ts').write_text(f'''import {{ defineConfig }} from '@tarojs/cli';

export default defineConfig({{
  projectName: '{name}',
  designWidth: 750,
  sourceRoot: 'src',
  outputRoot: 'dist',
  framework: 'react',
  compiler: {{ type: 'webpack5' }},
  mini: {{
    postcss: {{
      pxtransform: {{ enable: true }},
    }},
  }},
}});
''', encoding='utf-8')
    
    # src/app.tsx
    (project_path / 'src' / 'app.tsx').write_text('''import { Component } from 'react';
import './app.scss';

class App extends Component {
  render() { return this.props.children; }
}

export default App;
''', encoding='utf-8')
    
    # src/app.config.ts
    (project_path / 'src' / 'app.config.ts').write_text('''export default defineAppConfig({
  pages: [
    'pages/index/index',
  ],
  window: {
    navigationBarTitleText: '首页',
  },
});
''', encoding='utf-8')
    
    # src/app.scss
    (project_path / 'src' / 'app.scss').write_text("@import './styles/variables.scss';\n", encoding='utf-8')
    
    # src/styles/variables.scss（核心：安全区域 + 深色模式）
    (project_path / 'src' / 'styles' / 'variables.scss').write_text('''// 安全区域（必须使用）
$safe-area-top: env(safe-area-inset-top);
$safe-area-bottom: env(safe-area-inset-bottom);

// CSS 变量（基础库 2.11.0+）
:root {
  --color-primary: #07C160;
  --color-text: #1a1a1a;
  --color-text-secondary: #666;
  --bg-page: #f6f6f6;
  --bg-card: #fff;
  --safe-area-top: #{$safe-area-top};
  --safe-area-bottom: #{$safe-area-bottom};
}

@media (prefers-color-scheme: dark) {
  :root {
    --color-text: #e5e5e5;
    --color-text-secondary: #999;
    --bg-page: #191919;
    --bg-card: #2a2a2a;
  }
}

page {
  background: var(--bg-page);
  color: var(--color-text);
  padding-bottom: var(--safe-area-bottom);
}
''', encoding='utf-8')
    
    # 首页占位
    (project_path / 'src' / 'pages' / 'index').mkdir(exist_ok=True)
    (project_path / 'src' / 'pages' / 'index' / 'index.tsx').write_text('''import { View, Text } from '@tarojs/components';
import './index.scss';

export default function Index() {
  return (
    <View className="page">
      <Text>首页</Text>
    </View>
  );
}
''', encoding='utf-8')
    (project_path / 'src' / 'pages' / 'index' / 'index.scss').write_text('.page { padding: 32px; }\n', encoding='utf-8')
    (project_path / 'src' / 'pages' / 'index' / 'index.config.ts').write_text('''export default definePageConfig({
  navigationBarTitleText: '首页',
});
''', encoding='utf-8')
    
    # .gitignore
    (project_path / '.gitignore').write_text('''node_modules/
dist/
.DS_Store
*.log
''', encoding='utf-8')
    
    print("\n✅ 创建完成")
    print("\n后续步骤:")
    print(f"  cd {name}")
    print("  npm install")
    print("  npm run dev:weapp")
    
    return True


def main():
    parser = argparse.ArgumentParser(description='Taro 项目脚手架')
    parser.add_argument('--name', '-n', required=True, help='项目名称')
    parser.add_argument('--path', '-p', help='创建路径')
    args = parser.parse_args()
    
    return 0 if create_project(args.name, args.path) else 1


if __name__ == '__main__':
    exit(main())
