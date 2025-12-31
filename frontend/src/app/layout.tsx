import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter"
});

export const metadata: Metadata = {
  title: "AI Career Agent | Career Evaluation & Guidance",
  description: "Multi-agent AI system that evaluates your readiness for job roles and provides actionable career guidance",
  keywords: ["career", "AI", "job search", "CV analysis", "interview prep"],
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="dark">
      <body className={`${inter.variable} antialiased min-h-screen bg-[#0a0a0a]`}>
        <div className="min-h-screen bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-indigo-900/20 via-[#0a0a0a] to-[#0a0a0a]">
          {children}
        </div>
      </body>
    </html>
  );
}
