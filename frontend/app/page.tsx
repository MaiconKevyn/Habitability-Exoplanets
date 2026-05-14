import { AstroBioDashboard } from "@/components/AstroBioDashboard";
import { getFrontendData } from "@/lib/data";

export default async function Home() {
  const data = await getFrontendData();

  return <AstroBioDashboard manifest={data.manifest} payload={data.payload} />;
}
