"use client";

import { useEffect, useRef, useState } from "react";
import { motion, useScroll, useSpring, useTransform } from "framer-motion";

const FRAME_COUNT = 120;

export default function SequenceCanvas() {
  const containerRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [loaded, setLoaded] = useState(0);
  const [images, setImages] = useState<HTMLImageElement[]>([]);

  // 1. Preload Images
  useEffect(() => {
    const loadedImages: HTMLImageElement[] = [];
    let loadedCount = 0;

    for (let i = 0; i < FRAME_COUNT; i++) {
      const img = new Image();
      // Ensure your 120 frames are located at public/sequence/frame_0.webp to frame_119.webp
      img.src = `/sequence/frame_${i}.webp`;
      img.onload = () => {
        loadedCount++;
        setLoaded(Math.floor((loadedCount / FRAME_COUNT) * 100));
      };
      // For fallback/stub until you insert exactly 120 frames. Skip error logging to keep UI clean.
      img.onerror = () => {
        loadedCount++;
        setLoaded(Math.floor((loadedCount / FRAME_COUNT) * 100));
      }
      loadedImages.push(img);
    }
    setImages(loadedImages);
  }, []);

  // 2. Framer Motion Scroll Tracking
  const { scrollYProgress } = useScroll({
    target: containerRef,
    offset: ["start start", "end end"],
  });

  const smoothProgress = useSpring(scrollYProgress, {
    stiffness: 100,
    damping: 30,
    restDelta: 0.001,
  });

  // 3. Canvas Drawing & Resizing
  useEffect(() => {
    if (loaded < 100 || images.length === 0) return;

    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let animationFrameId: number;

    const render = () => {
      const parent = canvas.parentElement;
      if (!parent) return;
      
      // Update canvas internal dimensions to match display dimensions
      canvas.width = parent.clientWidth;
      canvas.height = parent.clientHeight;

      const progress = smoothProgress.get();
      // Safely bound the index
      const frameIndex = Math.min(
        FRAME_COUNT - 1,
        Math.max(0, Math.floor(progress * FRAME_COUNT))
      );
      
      const img = images[frameIndex];
      if (img && img.complete && img.naturalWidth !== 0) {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        // Calculate image "cover" scale
        const scale = Math.max(canvas.width / img.width, canvas.height / img.height);
        const x = (canvas.width / 2) - (img.width / 2) * scale;
        const y = (canvas.height / 2) - (img.height / 2) * scale;
        
        ctx.drawImage(img, x, y, img.width * scale, img.height * scale);
      }
      animationFrameId = requestAnimationFrame(render);
    };

    render();

    return () => {
      cancelAnimationFrame(animationFrameId);
    };
  }, [loaded, images, smoothProgress]);

  // Loading State
  if (loaded < 100) {
    return (
      <div className="h-screen w-full flex flex-col items-center justify-center bg-[#050505]">
        <div className="w-64 h-1 bg-white/20 rounded-full overflow-hidden">
          <div 
            className="h-full bg-cyan-400" 
            style={{ width: `${loaded}%`, transition: 'width 0.1s linear' }}
          />
        </div>
        <p className="mt-4 text-white/50 font-mono tracking-widest text-sm uppercase">
          Initializing 4D Core :: {loaded}%
        </p>
      </div>
    );
  }

  return (
    // 400vh wrapper defines the length of our scroll journey
    <div ref={containerRef} className="relative w-full h-[400vh]">
      <div className="sticky top-0 h-screen w-full overflow-hidden pointer-events-none">
        <canvas ref={canvasRef} className="w-full h-full object-cover" />
      </div>
    </div>
  );
}
