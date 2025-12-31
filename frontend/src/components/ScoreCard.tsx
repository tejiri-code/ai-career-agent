"use client";

interface ScoreCardProps {
    label: string;
    score: number;
    icon: string;
    description: string;
    isRisk?: boolean;
}

export default function ScoreCard({ label, score, icon, description, isRisk = false }: ScoreCardProps) {
    const getColor = (score: number, isRisk: boolean) => {
        if (isRisk) {
            if (score <= 30) return "#10b981"; // success
            if (score <= 60) return "#f59e0b"; // warning
            return "#ef4444"; // error
        } else {
            if (score >= 70) return "#10b981"; // success
            if (score >= 40) return "#f59e0b"; // warning
            return "#ef4444"; // error
        }
    };

    const color = getColor(score, isRisk);
    const size = 80;
    const strokeWidth = 6;
    const radius = (size - strokeWidth) / 2;
    const circumference = 2 * Math.PI * radius;
    const offset = circumference - (score / 100) * circumference;

    return (
        <div className="glass-card p-6 flex flex-col items-center text-center group hover:scale-[1.05] relative overflow-hidden">
            <div className="absolute top-0 right-0 p-2 opacity-10 group-hover:opacity-20 transition-opacity">
                <span className="text-4xl">{icon}</span>
            </div>

            <div className="relative mb-4">
                <svg width={size} height={size} className="transform -rotate-90">
                    <circle
                        cx={size / 2}
                        cy={size / 2}
                        r={radius}
                        stroke="rgba(255,255,255,0.05)"
                        strokeWidth={strokeWidth}
                        fill="none"
                    />
                    <circle
                        cx={size / 2}
                        cy={size / 2}
                        r={radius}
                        stroke={color}
                        strokeWidth={strokeWidth}
                        strokeDasharray={circumference}
                        style={{
                            strokeDashoffset: offset,
                            transition: 'stroke-dashoffset 1.5s cubic-bezier(0.16, 1, 0.3, 1)'
                        }}
                        strokeLinecap="round"
                        fill="none"
                    />
                </svg>
                <div className="absolute inset-0 flex items-center justify-center">
                    <span className="text-2xl font-black text-white">{score}</span>
                </div>
            </div>

            <h3 className="font-bold text-white mb-1 group-hover:text-indigo-400 transition-colors">{label}</h3>
            <p className="text-[10px] text-[var(--muted)] leading-tight">{description}</p>
        </div>
    );
}
