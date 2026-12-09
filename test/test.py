import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting 4-bit counter verification")

    # Initialize signals
    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # Generate one complete 10 us clock cycle
    async def pulse():
        dut.clk.value = 0
        await Timer(5, units="us")

        dut.clk.value = 1
        await Timer(5, units="us")

        dut.clk.value = 0

    # Check the counter value
    def check(expected):
        actual = int(dut.uo_out.value)

        assert actual == expected, (
            f"FAIL: Expected {expected}, got {actual}"
        )

        dut._log.info(f"PASS: Count = {actual}")

    # Test 1: Reset
    dut._log.info("TEST 1: Reset")

    for _ in range(3):
        await pulse()
        check(0)

    # Test 2: Disabled counter
    dut._log.info("TEST 2: Disabled counter")

    dut.rst_n.value = 1
    dut.ui_in.value = 0

    for _ in range(3):
        await pulse()
        check(0)

    # Test 3: Count and rollover
    dut._log.info("TEST 3: Counting and rollover")

    dut.ui_in.value = 1

    for i in range(1, 21):
        await pulse()
        check(i % 16)

    # Test 4: Hold current value
    dut._log.info("TEST 4: Hold at count 4")

    dut.ui_in.value = 0

    for _ in range(5):
        await pulse()
        check(4)

    # Test 5: Resume counting
    dut._log.info("TEST 5: Resume counting")

    dut.ui_in.value = 1

    for i in range(5, 9):
        await pulse()
        check(i)

    # Test 6: Reset while enabled
    dut._log.info("TEST 6: Reset while enabled")

    dut.rst_n.value = 0

    for _ in range(3):
        await pulse()
        check(0)

    dut._log.info("PASS: All counter tests completed")
