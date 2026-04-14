import type { Metadata } from "next";
import { Space_Grotesk, Inter } from "next/font/google";
import "./globals.css";

const spaceGrotesk = Space_Grotesk({
  variable: "--font-space-grotesk",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
});

const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700", "800", "900"],
});

export const metadata: Metadata = {
  title: {
    default: "Kings Driven | Sovereign AI Development Agency — Dubai",
    template: "%s | Kings Driven",
  },
  description:
    "Kings Driven is an elite AI Development & Performance Marketing Agency for the top 0.1%. Bespoke sovereign intelligence systems, autonomous agent swarms, and hyper-scale marketing machines for UHNWIs, family offices, and state funds. Dubai, UAE.",
  keywords: [
    "AI Development Agency Dubai",
    "elite AI consulting UAE",
    "billionaire AI strategy",
    "sovereign AI infrastructure",
    "UHNWI marketing agency",
    "MGX AI partner",
    "G42 AI development",
    "bespoke LLM agency Dubai",
    "sovereign wealth fund AI",
    "Kings Driven",
    "AI agency Abu Dhabi",
    "UAE AI strategy 2031 partner",
  ],
  openGraph: {
    title: "Kings Driven | Sovereign AI Development Agency — Dubai",
    description:
      "Bespoke sovereign intelligence systems and hyper-scale marketing machines for the top 0.1%. Dubai, UAE.",
    type: "website",
    locale: "en_US",
    siteName: "Kings Driven",
    url: "https://kingsdrippingswag.io",
    images: [
      {
        url: "https://kingsdrippingswag.io/og-image.png",
        width: 1200,
        height: 630,
        alt: "Kings Driven — Sovereign AI Agency",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Kings Driven | Sovereign AI Development Agency — Dubai",
    description:
      "Sovereign intelligence systems for UHNWIs, family offices, and state funds. Dubai, UAE.",
    images: ["https://kingsdrippingswag.io/og-image.png"],
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      "max-video-preview": -1,
      "max-image-preview": "large",
      "max-snippet": -1,
    },
  },
  alternates: {
    canonical: "https://kingsdrippingswag.io",
  },
};

const jsonLd = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://kingsdrippingswag.io/#organization",
      name: "Kings Driven",
      url: "https://kingsdrippingswag.io",
      logo: {
        "@type": "ImageObject",
        url: "https://kingsdrippingswag.io/kings-drip-logo.png",
      },
      description:
        "Elite AI Development & Performance Marketing Agency for the top 0.1%. Sovereign intelligence systems for UHNWIs, family offices, and state funds.",
      address: {
        "@type": "PostalAddress",
        addressLocality: "Dubai",
        addressCountry: "AE",
      },
      contactPoint: {
        "@type": "ContactPoint",
        email: "elite@kingsdrippingswag.io",
        contactType: "sales",
        areaServed: ["AE", "SA", "GB", "US"],
      },
    },
    {
      "@type": "WebSite",
      "@id": "https://kingsdrippingswag.io/#website",
      url: "https://kingsdrippingswag.io",
      name: "Kings Driven",
      publisher: { "@id": "https://kingsdrippingswag.io/#organization" },
    },
    {
      "@type": "Service",
      "@id": "https://kingsdrippingswag.io/#service-ai",
      name: "Sovereign AI Development",
      provider: { "@id": "https://kingsdrippingswag.io/#organization" },
      description:
        "Bespoke LLMs, proprietary RAG pipelines, and automated agent swarms for multi-billion dollar family offices and state funds.",
      areaServed: "AE",
    },
    {
      "@type": "Service",
      "@id": "https://kingsdrippingswag.io/#service-marketing",
      name: "Elite Performance Marketing",
      provider: { "@id": "https://kingsdrippingswag.io/#organization" },
      description:
        "AI-driven precision campaigns for UHNWIs using narrative control and sovereign-grade lead extraction.",
      areaServed: "AE",
    },
  ],
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${spaceGrotesk.variable} ${inter.variable} h-full antialiased`}
    >
      <head>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
        />
      </head>
      <body
        className="min-h-full flex flex-col"
        style={{ fontFamily: "var(--font-inter), sans-serif" }}
      >
        {children}
      </body>
    </html>
  );
}
