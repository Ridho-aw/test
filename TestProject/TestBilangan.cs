using modul12_103082400024;

namespace TestProject
{
    [TestClass]
    public sealed class TestBilangan
    {
        [TestMethod]
        public void TestPangkat()
        {
            var form = new Form1();
            Assert.AreEqual(1, form.CariNilaiPangkat(0, 0));   // Tes aturan i
            Assert.AreEqual(-1, form.CariNilaiPangkat(2, -1)); // Tes aturan ii
            Assert.AreEqual(-2, form.CariNilaiPangkat(101, 5));// Tes aturan iii
            Assert.AreEqual(8, form.CariNilaiPangkat(2, 3));   // Tes normal
        }
    }
}
