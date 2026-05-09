using tpmodul12_103082400024;

namespace TestTpmodul12
{
    [TestClass]
    public class CariTandaBilanganTests
    {
        [TestMethod]
        public void TestPositif()
        {
            var form = new Form1();
            Assert.AreEqual("Positif", form.CariTandaBilangan(10));
        }

        [TestMethod]
        public void TestNegatif()
        {
            var form = new Form1();
            Assert.AreEqual("Negatif", form.CariTandaBilangan(-5));
        }

        [TestMethod]
        public void TestNol()
        {
            var form = new Form1();
            Assert.AreEqual("Nol", form.CariTandaBilangan(0));
        }
    }
}
