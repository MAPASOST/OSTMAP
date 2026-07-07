import dataset from "@/data/programs.json";
import type { Program, ProgramDataset } from "@/lib/types";
import AppShell from "@/components/AppShell";

export default function Home() {
  const data = dataset as unknown as ProgramDataset;
  return <AppShell programs={data.programs as Program[]} generatedAt={data.generatedAt} />;
}
