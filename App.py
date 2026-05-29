from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    my_data = {
        'name': 'Ebtisam Elgnady',
        'title': 'AI & Software Engineering Student (3rd Year)',
        'bio': 'Driven Artificial Intelligence Engineering student with 3+ years of experience building autonomous software solutions. I specialize in bridging AI engineering with modern interfaces and automation.',
        
        # المهارات مع نسب مئوية لتظهر على شكل أشرطة تقدم (Progress Bars) مضيئة مثل الصورة تماماً
        'skills': [
            {'name': 'AI Agent Design & LangChain', 'level': '95%'},
            {'name': 'Python (Flask / Advanced Backend)', 'level': '90%'},
            {'name': 'C# (.NET Core) & SQL Server', 'level': '85%'},
            {'name': 'Frontend & UI Engineering (Bootstrap)', 'level': '80%'}
        ],
        
        'projects': [
            {
                'title': 'Autonomous AI Agent 📚',
                'tech': 'Python, LangChain',
                'desc': 'Advanced AI Agent built with Tool Calling architecture to autonomously query university configurations.'
            },
            {
                'title': 'WhatsApp Automation Bot 📡',
                'tech': 'Node.js, Flask, Docker',
                'desc': 'Smart bot featuring QR authentication via Telegram API and persistent Docker session routing.'
            },
            {
                'title': 'Full Uber Architecture Clone 🚗',
                'tech': 'C#, .NET Core, SQL',
                'desc': 'Comprehensive backend system replicating dependency injections and relational layout logic.'
            }
        ]
    }
    return render_template('index.html', data=my_data)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)